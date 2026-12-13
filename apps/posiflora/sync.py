"""Синхронизация данных из Posiflora в БД проекта.

Особенности реального API Posiflora (проверено на flowerli.posiflora.com):
1. Серверные фильтры (`filter[...]`) ИГНОРИРУЮТСЯ — API всегда отдаёт всю коллекцию.
   Поэтому: всегда тянем полную коллекцию, а инкрементальность делаем ЛОКАЛЬНО —
   пропускаем записи, у которых `updatedAt` не новее сохранённого курсора.
2. Каталог букетов — это `specifications` (публичные, с minPrice/maxPrice и картинками).
   `bouquets` — история проданных букетов (public=false), в каталог не идёт.
3. Остатки — `specification-variant-items.qty`: общемагазинный остаток по спецификации,
   без привязки к точке, поэтому пишем его в «главную» точку.
4. Заказы/клиенты зеркалятся в PosifloraRecord (полный JSON:API ресурс).
"""
from __future__ import annotations

import logging
from dataclasses import dataclass, field
from datetime import datetime

from django.conf import settings
from django.db import transaction
from django.utils import timezone

from apps.catalog.models import Product

from .client import PosifloraAuthError, PosifloraClient, PosifloraError
from .mappers import (
    attach_category,
    build_included_index,
    parse_dt,
    parse_quantity,
    primary_store,
    rel_id,
    set_stock,
    upsert_category,
    upsert_product,
    upsert_store,
)
from .models import PosifloraRecord, PosifloraSyncState

logger = logging.getLogger(__name__)

# Posiflora ограничивает page[size] значением 300 (иначе 422).
POSIFLORA_MAX_PAGE_SIZE = 300
PAGE_SIZE = max(min(settings.POSIFLORA_PAGE_SIZE, POSIFLORA_MAX_PAGE_SIZE), 1)


@dataclass
class SyncResult:
    entity: str
    created: int = 0
    updated: int = 0
    skipped: int = 0
    error: str = ""

    @property
    def ok(self) -> bool:
        return not self.error

    def as_dict(self) -> dict:
        return {
            "entity": self.entity,
            "created": self.created,
            "updated": self.updated,
            "skipped": self.skipped,
            "error": self.error,
        }


@dataclass
class PosifloraSyncer:
    full: bool = False
    client: PosifloraClient | None = None
    results: dict[str, SyncResult] = field(default_factory=dict)

    def __post_init__(self):
        if self.client is None:
            self.client = PosifloraClient()

    # ---------- служебное ----------

    def _state(self, entity: str) -> PosifloraSyncState:
        state, _ = PosifloraSyncState.objects.get_or_create(entity=entity)
        return state

    @staticmethod
    def _max_updated(resources: list[dict]) -> datetime | None:
        best = None
        for res in resources:
            a = res.get("attributes") or {}
            for key in ("updatedAt", "modifiedAt", "createdAt"):
                dt = parse_dt(a.get(key))
                if dt:
                    if best is None or dt > best:
                        best = dt
                    break
        return best

    def _finalize(self, result: SyncResult, state: PosifloraSyncState, new_cursor):
        if result.error:
            state.last_error = result.error[:2000]
            state.save(update_fields=["last_error", "updated_at"])
            return
        state.items_created = result.created
        state.items_updated = result.updated
        state.last_error = ""
        state.last_synced_at = timezone.now()
        if new_cursor:
            state.cursor = new_cursor
        elif self.full:
            state.cursor = state.last_synced_at
        state.save()

    def _fetch_page(self, path: str, params: dict, page_number: int, page_size: int) -> dict:
        """Fetches a page, понижая page[size] при 422 (у коллекций разные лимиты)."""
        size = page_size
        while True:
            try:
                return self.client.get(
                    path, params={**params, "page[size]": size, "page[number]": page_number}
                )
            except PosifloraError as exc:
                msg = str(exc)
                too_big = "Page size" in msg or "pageSize" in msg
                if too_big and size > 1:
                    size = min(size, 100) if size > 100 else size // 2
                    logger.info("Posiflora %s: уменьшаем page[size] до %s", path, size)
                    continue
                raise

    def _full_collection(self, path: str, include: str | None = None):
        """Генератор по ВСЕМ страницам коллекции (серверные фильтры бесполезны)."""
        params = {}
        if include:
            params["include"] = include

        page_number = 1
        while True:
            payload = self._fetch_page(path, params, page_number, PAGE_SIZE)
            data = payload.get("data") or []
            if not data:
                # Пустая страница допустима только если коллекция реально закончилась.
                total = (payload.get("meta") or {}).get("total")
                if page_number == 1 and total not in (0, None):
                    raise PosifloraError(
                        f"{path}: пустой ответ при total={total} (page[size]={PAGE_SIZE})"
                    )
                break
            yield payload, data

            meta = payload.get("meta") or {}
            total = meta.get("total")
            size = (meta.get("page") or {}).get("size") or PAGE_SIZE
            if total is not None and page_number * size >= int(total):
                break
            page_number += 1
            if page_number > 10_000:  # страховка от бесконечного цикла
                logger.warning("Posiflora: превышен лимит страниц для %s", path)
                break

    # ---------- простые справочники ----------

    def _sync_plain(self, entity: str, path: str, upsert) -> SyncResult:
        result = SyncResult(entity)
        state = self._state(entity)
        cursor = state.cursor
        try:
            for payload, data in self._full_collection(path):
                with transaction.atomic():
                    for res in data:
                        if (res.get("attributes") or {}).get("deleted"):
                            result.skipped += 1
                            continue
                        _, created = upsert(res)
                        result.created += int(created)
                        result.updated += int(not created)
                page_cursor = self._max_updated(data)
                if page_cursor and (cursor is None or page_cursor > cursor):
                    cursor = page_cursor
        except PosifloraAuthError as exc:
            result.error = f"Аутентификация: {exc}"
        except PosifloraError as exc:
            result.error = str(exc)
        self._finalize(result, state, cursor)
        self.results[result.entity] = result
        return result

    def sync_stores(self) -> SyncResult:
        return self._sync_plain(PosifloraSyncState.Entity.STORES, "/v1/stores", upsert_store)

    def sync_categories(self) -> SyncResult:
        return self._sync_plain(PosifloraSyncState.Entity.CATEGORIES, "/v1/categories", upsert_category)

    # ---------- товары ----------

    def _should_skip(self, res: dict, cursor: datetime | None, result: SyncResult) -> bool:
        updated = self._max_updated([res])
        if not self.full and cursor and updated and updated <= cursor:
            result.skipped += 1
            return True
        return False

    def _sync_products(self, entity: str, path: str, kind: str, include: str | None) -> SyncResult:
        result = SyncResult(entity)
        state = self._state(entity)
        cursor = state.cursor
        try:
            for payload, data in self._full_collection(path, include=include):
                included = build_included_index(payload)
                with transaction.atomic():
                    for res in data:
                        a = res.get("attributes") or {}
                        if a.get("deleted") or a.get("public") is False:
                            result.skipped += 1
                            continue
                        if self._should_skip(res, cursor, result):
                            continue

                        product, created = upsert_product(res, kind=kind, included=included)

                        category_external = rel_id(res, "category")
                        if category_external:
                            category_res = included.get(("categories", category_external))
                            if category_res:
                                category, _ = upsert_category(category_res)
                            else:
                                path_titles = a.get("path") or []
                                fallback = str(path_titles[-1]) if path_titles else None
                                category, _ = upsert_category(
                                    {"id": category_external, "attributes": {"title": ""}},
                                    fallback_title=fallback,
                                )
                            attach_category(product, category)

                        result.created += int(created)
                        result.updated += int(not created)
                page_cursor = self._max_updated(data)
                if page_cursor and (cursor is None or page_cursor > cursor):
                    cursor = page_cursor
        except PosifloraAuthError as exc:
            result.error = f"Аутентификация: {exc}"
        except PosifloraError as exc:
            result.error = str(exc)
        self._finalize(result, state, cursor)
        self.results[result.entity] = result
        return result

    def sync_bouquets(self) -> SyncResult:
        """Публичный каталог букетов = specifications."""
        return self._sync_products(
            PosifloraSyncState.Entity.BOUQUETS,
            "/v1/specifications",
            "specification",
            include="logo,images",
        )

    def sync_inventory_items(self) -> SyncResult:
        # include=logo обязателен: без него связь приходит, а картинка — нет.
        return self._sync_products(
            PosifloraSyncState.Entity.INVENTORY_ITEMS,
            "/v1/inventory-items",
            "inventory-item",
            include="logo",
        )

    # ---------- остатки ----------

    def sync_stock(self) -> SyncResult:
        """Остатки из `specification-variant-items.qty` -> InventoryItem «главной» точки.

        qty — общий остаток позиции по магазину, без разбивки по точкам,
        поэтому пишем его в «главную» точку.
        """
        result = SyncResult(PosifloraSyncState.Entity.STOCK)
        state = self._state(PosifloraSyncState.Entity.STOCK)
        store = primary_store()
        if store is None:
            result.error = "Нет точек продаж — сначала синхронизируйте stores"
            self._finalize(result, state, None)
            self.results[result.entity] = result
            return result

        # В публичном API связь «спецификация (букет) -> вариант» не отдаётся,
        # поэтому остаток букета восстановить нельзя. Считаем остатки по inventory-items:
        # в specification-variant-items есть прямой relationship.item.
        try:
            totals: dict[str, int] = {}
            for payload, data in self._full_collection("/v1/specification-variant-items"):
                for res in data:
                    item_id = rel_id(res, "item")
                    if not item_id:
                        continue
                    totals[str(item_id)] = totals.get(str(item_id), 0) + parse_quantity(
                        (res.get("attributes") or {}).get("qty")
                    )

            with transaction.atomic():
                products = {
                    p.external_id: p
                    for p in Product.objects.filter(external_id__in=list(totals.keys()))
                }
                for item_id, qty in totals.items():
                    product = products.get(item_id)
                    if product is None:
                        result.skipped += 1
                        continue
                    set_stock(product, store, qty)
                    result.updated += 1
        except PosifloraAuthError as exc:
            result.error = f"Аутентификация: {exc}"
        except PosifloraError as exc:
            result.error = str(exc)

        self._finalize(result, state, timezone.now())
        self.results[result.entity] = result
        return result

    # ---------- зеркало ----------

    def _sync_mirror(self, entity: str, record_entity: str, path: str) -> SyncResult:
        result = SyncResult(entity)
        if not settings.POSIFLORA_MIRROR_ORDERS:
            result.skipped += 1
            return result

        state = self._state(entity)
        cursor = state.cursor
        try:
            for payload, data in self._full_collection(path):
                with transaction.atomic():
                    for res in data:
                        external_id = res.get("id")
                        if not external_id:
                            result.skipped += 1
                            continue
                        updated = self._max_updated([res])
                        if not self.full and cursor and updated and updated <= cursor:
                            result.skipped += 1
                            continue
                        _, created = PosifloraRecord.objects.update_or_create(
                            entity=record_entity,
                            external_id=str(external_id),
                            defaults={
                                "attributes": res.get("attributes") or {},
                                "relationships": res.get("relationships") or {},
                                "external_updated_at": updated,
                                "raw": res,
                            },
                        )
                        result.created += int(created)
                        result.updated += int(not created)
                page_cursor = self._max_updated(data)
                if page_cursor and (cursor is None or page_cursor > cursor):
                    cursor = page_cursor
        except PosifloraAuthError as exc:
            result.error = f"Аутентификация: {exc}"
        except PosifloraError as exc:
            result.error = str(exc)
        self._finalize(result, state, cursor)
        self.results[result.entity] = result
        return result

    def sync_orders(self) -> SyncResult:
        return self._sync_mirror(
            PosifloraSyncState.Entity.ORDERS, PosifloraRecord.Entity.ORDER, "/v1/orders"
        )

    def sync_customers(self) -> SyncResult:
        return self._sync_mirror(
            PosifloraSyncState.Entity.CUSTOMERS, PosifloraRecord.Entity.CUSTOMER, "/v1/customers"
        )

    # ---------- запуск ----------

    RUNNERS = {
        PosifloraSyncState.Entity.STORES: "sync_stores",
        PosifloraSyncState.Entity.CATEGORIES: "sync_categories",
        PosifloraSyncState.Entity.BOUQUETS: "sync_bouquets",
        PosifloraSyncState.Entity.INVENTORY_ITEMS: "sync_inventory_items",
        PosifloraSyncState.Entity.STOCK: "sync_stock",
        PosifloraSyncState.Entity.ORDERS: "sync_orders",
        PosifloraSyncState.Entity.CUSTOMERS: "sync_customers",
    }

    def run(self, entities: list[str] | None = None) -> list[SyncResult]:
        entities = entities or settings.POSIFLORA_SYNC_ENTITIES
        results = []
        for entity in entities:
            runner_name = self.RUNNERS.get(entity)
            if not runner_name:
                logger.warning("Неизвестная сущность Posiflora: %s", entity)
                continue
            logger.info("Posiflora: синхронизация %s (full=%s)", entity, self.full)
            result = getattr(self, runner_name)()
            logger.info(
                "Posiflora: %s -> создано %s, обновлено %s, пропущено %s, ошибка=%s",
                entity, result.created, result.updated, result.skipped, result.error or "-",
            )
            results.append(result)
        return results


def sync_all(entities: list[str] | None = None, full: bool = False) -> list[SyncResult]:
    return PosifloraSyncer(full=full).run(entities)
