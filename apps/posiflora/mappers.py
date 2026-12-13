"""Преобразование JSON:API-ресурсов Posiflora в модели проекта.

Реальная схема API (flowerli.posiflora.com):
- stores                     — точки продаж (1 шт.)
- categories                 — категории товаров (title, path, pathIds, deleted, status)
- specifications             — публичный каталог букетов (title, minPrice/maxPrice, public, status,
                               relationships: category, images/logo)
- specification-with-variants + specification-variants + specification-variant-items
                             — варианты букетов и остатки (qty по спецификации, без привязки к точке)
- inventory-items            — номенклатура одиночных товаров (title, priceMax, itemType, public)
- orders / customers         — зеркалятся как есть
- bouquets                   — история проданных букетов (public=false), НЕ каталог
"""
from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal, InvalidOperation

from django.utils import timezone
from django.utils.text import slugify

from apps.catalog.models import Category, InventoryItem, Product, ProductType, StoreLocation


# ---------- утилиты ----------

def parse_dt(value) -> datetime | None:
    if not value:
        return None
    if isinstance(value, datetime):
        dt = value
    else:
        raw = str(value).strip()
        try:
            d = date.fromisoformat(raw)
            dt = datetime(d.year, d.month, d.day)
        except ValueError:
            try:
                dt = datetime.fromisoformat(raw.replace("Z", "+00:00"))
            except ValueError:
                return None
    if timezone.is_naive(dt):
        dt = timezone.make_aware(dt, timezone.get_current_timezone())
    return dt


def to_decimal(value) -> Decimal | None:
    if value is None or value == "":
        return None
    try:
        return Decimal(str(value))
    except (InvalidOperation, ValueError):
        return None


def parse_quantity(value) -> int:
    if value is None or value == "":
        return 0
    try:
        return max(int(Decimal(str(value).replace(",", "."))), 0)
    except (InvalidOperation, ValueError):
        return 0


def attrs(resource: dict) -> dict:
    return resource.get("attributes") or {}


def rel_id(resource: dict, rel: str) -> str | None:
    data = ((resource.get("relationships") or {}).get(rel) or {}).get("data")
    return data.get("id") if isinstance(data, dict) else None


def rel_ids(resource: dict, rel: str) -> list[dict]:
    data = ((resource.get("relationships") or {}).get(rel) or {}).get("data")
    if data is None:
        return []
    return data if isinstance(data, list) else [data]


def build_included_index(payload: dict) -> dict[tuple[str, str], dict]:
    return {(r.get("type"), r.get("id")): r for r in payload.get("included") or []}


# Posiflora отдаёт картинку ресурсом `images` с несколькими размерами.
# fileShop — оптимизированный размер под каталог, fileLogo — квадрат, file — оригинал.
IMAGE_FIELDS = ("fileShop", "fileMedium", "fileLogoSec", "fileLogo", "fileSmall", "file")


def image_url_from(resource: dict, included: dict | None) -> str:
    """Достаёт URL картинки из relationship logo/images -> included-ресурс `images`."""
    if not included:
        return ""
    for rel in ("logo", "images"):
        for item in rel_ids(resource, rel):
            res = included.get((item.get("type"), item.get("id")))
            if not res:
                continue
            a = attrs(res)
            for field in IMAGE_FIELDS:
                value = a.get(field)
                if value:
                    return str(value)
    return ""


def _unique_slug(model, title: str, fallback: str) -> str:
    base = (slugify(title, allow_unicode=True) or fallback)[:180]
    slug = base
    suffix = 2
    while model.objects.filter(slug=slug).exists():
        slug = f"{base}-{suffix}"[:200]
        suffix += 1
    return slug


# ---------- точки продаж ----------

def upsert_store(resource: dict) -> tuple[StoreLocation, bool]:
    a = attrs(resource)
    external_id = str(resource["id"]) if resource.get("id") else None

    title = (a.get("title") or "").strip()
    city = (a.get("addressCity") or "").strip()
    street = (a.get("address") or "").strip()
    address = ", ".join(p for p in (city, street) if p)
    phone = (a.get("phone") or a.get("phoneNumber") or "").strip()

    store = None
    if external_id:
        store = StoreLocation.objects.filter(external_id=external_id).first()
    if store is None and title:
        store = StoreLocation.objects.filter(name__iexact=title).first()

    if store:
        changed = []
        if title:
            store.name = title[:160]
            changed.append("name")
        if address:
            store.address = address[:255]
            changed.append("address")
        if phone:
            store.phone = phone[:40]
            changed.append("phone")
        if external_id and not store.external_id:
            store.external_id = external_id
            changed.append("external_id")
        if not store.is_active:
            store.is_active = True
            changed.append("is_active")
        if changed:
            store.save(update_fields=changed)
        return store, False

    store = StoreLocation.objects.create(
        external_id=external_id,
        name=(title or address or f"Точка {external_id}")[:160],
        address=(address or title or "")[:255],
        phone=phone[:40],
    )
    return store, True


def primary_store() -> StoreLocation | None:
    """Точка, к которой относим общемагазинные остатки Posiflora.

    Приоритет: импортированная из Posiflora (есть external_id), иначе первая активная.
    """
    return (
        StoreLocation.objects.filter(external_id__isnull=False)
        .exclude(external_id="")
        .order_by("id")
        .first()
        or StoreLocation.objects.filter(is_active=True).order_by("id").first()
        or StoreLocation.objects.order_by("id").first()
    )


# ---------- категории ----------

def upsert_category(resource: dict, fallback_title: str | None = None) -> tuple[Category, bool]:
    a = attrs(resource)
    external_id = str(resource["id"]) if resource.get("id") else None

    title = (a.get("title") or "").strip()
    if not title:
        path = a.get("path") or []
        if path:
            title = str(path[-1])
    title = title or (fallback_title or "").strip()

    category = None
    if external_id:
        category = Category.objects.filter(external_id=external_id).first()
    if category is None and title:
        category = Category.objects.filter(name__iexact=title).first()

    if category:
        changed = []
        if title and category.name != title[:120]:
            category.name = title[:120]
            changed.append("name")
        if external_id and not category.external_id:
            category.external_id = external_id
            changed.append("external_id")
        changed.append("is_active")
        category.is_active = True
        category.save(update_fields=changed)
        return category, False

    title = title or f"Категория {external_id}"
    category = Category.objects.create(
        name=title[:120],
        slug=_unique_slug(Category, title, f"category-{external_id}")[:140],
        external_id=external_id,
    )
    return category, True


# ---------- товары ----------

def _map_specification(resource: dict, included: dict | None) -> dict:
    """Спецификация (букет) -> данные товара."""
    a = attrs(resource)
    title = (a.get("title") or "").strip() or f"Букет {resource.get('id')}"

    price = to_decimal(a.get("minPrice"))
    if price is None:
        price = to_decimal(a.get("maxPrice"))
    price = price or Decimal("0")

    status = (a.get("status") or "").lower()
    active = status != "deleted" and a.get("public") is not False

    return {
        "name": title[:180],
        "product_type": ProductType.BOUQUET,
        "description": (a.get("description") or "").strip(),
        "price": price,
        "is_active": active,
        "image_url": image_url_from(resource, included),
        "updated_at": parse_dt(a.get("updatedAt")),
    }


def _map_inventory_item(resource: dict, included: dict | None) -> dict:
    a = attrs(resource)
    title = (a.get("title") or "").strip() or f"Товар {resource.get('id')}"

    price = to_decimal(a.get("priceMax"))
    if price is None or price == 0:
        price = to_decimal(a.get("priceMin"))
    price = price or Decimal("0")

    item_type = (a.get("itemType") or "").lower()
    if item_type in ("bouquet",):
        ptype = ProductType.BOUQUET
    elif item_type in ("service", "package", "certificate"):
        ptype = ProductType.OTHER
    else:
        ptype = ProductType.FLOWER

    return {
        "name": title[:180],
        "product_type": ptype,
        "description": (a.get("description") or "").strip(),
        "price": price,
        "is_active": not a.get("deleted") and a.get("public") is not False,
        "image_url": image_url_from(resource, included),
        "updated_at": parse_dt(a.get("updatedAt")),
    }


def upsert_product(
    resource: dict,
    kind: str = "specification",
    included: dict | None = None,
) -> tuple[Product, bool]:
    """kind: 'specification' | 'inventory-item'."""
    data = _map_specification(resource, included) if kind == "specification" else _map_inventory_item(resource, included)
    external_id = str(resource["id"]) if resource.get("id") else None

    product = None
    if external_id:
        product = Product.objects.filter(external_id=external_id).first()
    if product is None:
        product = Product.objects.filter(name__iexact=data["name"]).first()

    created = product is None
    if created:
        product = Product(slug=_unique_slug(Product, data["name"], f"product-{external_id}")[:200])

    if external_id:
        product.external_id = external_id
    product.name = data["name"]
    product.product_type = data["product_type"]
    product.price = data["price"]
    product.is_active = data["is_active"]
    if data["description"]:
        product.description = data["description"]
    if data["image_url"]:
        product.external_image_url = data["image_url"][:500]
    if data["updated_at"]:
        product.external_updated_at = data["updated_at"]
    # ВАЖНО: bestseller и is_new — ручные поля витрины.
    # Posiflora их не присылает, поэтому синхронизация их НЕ трогает.
    product.save()
    return product, created


def attach_category(product: Product, category: Category) -> None:
    if product.category_id != category.id:
        product.category_id = category.id
        product.save(update_fields=["category"])
    product.categories.add(category)


def set_stock(product: Product, store: StoreLocation, quantity: int) -> None:
    InventoryItem.objects.update_or_create(
        product=product,
        store=store,
        defaults={"quantity": max(quantity, 0)},
    )
