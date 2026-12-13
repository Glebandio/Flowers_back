from django.test import TestCase, override_settings

from apps.catalog.models import Category, InventoryItem, Product, ProductType, StoreLocation

from .models import PosifloraRecord, PosifloraSyncState
from .sync import PosifloraSyncer


class _FakeClient:
    """Подменяет PosifloraClient: отдаёт данные постранично, как настоящий API.

    Обратите внимание: реальный API ИГНОРИРУЕТ filter[...] — фейк ведёт себя так же.
    """

    def __init__(self, collections):
        self.collections = collections

    def get(self, path, params=None):
        params = params or {}
        data = self.collections.get(path, [])
        page = int(params.get("page[number]", 1))
        size = int(params.get("page[size]", 100))
        start = (page - 1) * size
        chunk = data[start : start + size]
        return {
            "data": chunk,
            "included": self.collections.get("_included", []),
            "meta": {"page": {"number": page, "size": size}, "total": len(data)},
        }


STORE_ID = "9a720a19-8816-4167-9abd-5ac40421186b"
CATEGORY_ID = "e0b843f0-54bc-402c-983a-add486c161a3"
SPEC_ID = "05b7c736-f57b-4894-ae13-cc6c9a04cb66"
ITEM_ID = "01f93004-3114-441b-8cf6-8d39a2b3b048"

COLLECTIONS = {
    "/v1/stores": [
        {
            "type": "stores",
            "id": STORE_ID,
            "attributes": {
                "title": 'Салон цветов "Не Букет"',
                "addressCity": "Екатеринбург",
                "address": "ул. 8 Марта, д. 142",
            },
        }
    ],
    "/v1/categories": [
        {
            "type": "categories",
            "id": CATEGORY_ID,
            "attributes": {"title": "Розы", "path": ["Цветы"], "deleted": False},
        },
        {
            "type": "categories",
            "id": "deleted-cat",
            "attributes": {"title": "Удалённая", "deleted": True},
        },
    ],
    "/v1/specifications": [
        {
            "type": "specifications",
            "id": SPEC_ID,
            "attributes": {
                "title": "Букет 25 роз",
                "minPrice": 3500,
                "maxPrice": 4200,
                "public": True,
                "status": "on",
                "updatedAt": "2026-01-02T10:00:00+00:00",
            },
            "relationships": {
                "category": {"data": {"type": "categories", "id": CATEGORY_ID}},
                "logo": {"data": None},
            },
        },
        {
            "type": "specifications",
            "id": "deleted-spec",
            "attributes": {"title": "Устаревший букет", "status": "deleted", "public": False},
        },
        {
            "type": "specifications",
            "id": "private-spec",
            "attributes": {"title": "Скрытый букет", "public": False, "status": "on"},
        },
    ],
    "/v1/inventory-items": [
        {
            "type": "inventory-items",
            "id": ITEM_ID,
            "attributes": {
                "title": "Роза одноголовая Импорт Вегги",
                "priceMax": 400,
                "priceMin": 0,
                "itemType": "item",
                "public": True,
                "deleted": False,
                "updatedAt": "2026-05-04T06:11:37+00:00",
            },
            "relationships": {"category": {"data": {"type": "categories", "id": CATEGORY_ID}}},
        },
        {
            "type": "inventory-items",
            "id": "hidden-item",
            "attributes": {"title": "Скрытый товар", "public": False},
        },
    ],
    "/v1/specification-with-variants": [
        {
            "type": "specification-with-variants",
            "id": "swv-1",
            "attributes": {},
            "relationships": {"specification": {"data": {"type": "specifications", "id": SPEC_ID}}},
        }
    ],
    "/v1/specification-variant-items": [
        {
            "type": "specification-variant-items",
            "id": "svi-1",
            "attributes": {"qty": 7},
            "relationships": {
                "item": {"data": {"type": "inventory-items", "id": ITEM_ID}},
                "specificationVariant": {
                    "data": {"type": "specification-with-variants", "id": "swv-1"}
                },
            },
        },
        {
            "type": "specification-variant-items",
            "id": "svi-2",
            "attributes": {"qty": 3},
            "relationships": {
                "specificationVariant": {
                    "data": {"type": "specification-with-variants", "id": "swv-1"}
                },
            },
        },
    ],
    "/v1/orders": [
        {
            "type": "orders",
            "id": "order-1",
            "attributes": {
                "status": "done",
                "date": "2026-05-03",
                "totalAmount": 7200,
                "updatedAt": "2026-05-03T15:08:39+00:00",
            },
            "relationships": {"store": {"data": {"type": "stores", "id": STORE_ID}}},
        }
    ],
    "/v1/customers": [
        {
            "type": "customers",
            "id": "customer-1",
            "attributes": {"title": "Дарья", "phone": "9995592912"},
        }
    ],
}


@override_settings(
    POSIFLORA_DOMAIN="https://flowerli.posiflora.com",
    POSIFLORA_API_KEY="test-key",
    POSIFLORA_MIRROR_ORDERS=True,
    POSIFLORA_CREATE_MISSING_REFS=True,
    POSIFLORA_PRODUCTS_ACTIVE=True,
    POSIFLORA_PAGE_SIZE=2,  # намеренно небольшой размер страницы — проверяем пагинацию
)
class PosifloraSyncTests(TestCase):
    def run_sync(self, entities=None, full=True):
        syncer = PosifloraSyncer(full=full, client=_FakeClient(COLLECTIONS))
        return syncer.run(entities)

    def test_full_sync_populates_catalog(self):
        results = self.run_sync()
        self.assertTrue(all(r.ok for r in results), [r.as_dict() for r in results])

        store = StoreLocation.objects.get(external_id=STORE_ID)
        self.assertEqual(store.name, 'Салон цветов "Не Букет"')
        self.assertEqual(store.address, "Екатеринбург, ул. 8 Марта, д. 142")

        # Удалённые категории не импортируются
        self.assertTrue(Category.objects.filter(external_id=CATEGORY_ID, name="Розы").exists())
        self.assertFalse(Category.objects.filter(name="Удалённая").exists())

        bouquet = Product.objects.get(external_id=SPEC_ID)
        self.assertEqual(bouquet.product_type, ProductType.BOUQUET)
        self.assertEqual(str(bouquet.price), "3500.00")
        self.assertEqual(bouquet.category, Category.objects.get(external_id=CATEGORY_ID))

        flower = Product.objects.get(external_id=ITEM_ID)
        self.assertEqual(flower.product_type, ProductType.FLOWER)
        self.assertEqual(str(flower.price), "400.00")

        # non-public не импортируем
        self.assertFalse(Product.objects.filter(name="Скрытый букет").exists())
        self.assertFalse(Product.objects.filter(name="Скрытый товар").exists())

    def test_stock_summed_per_inventory_item(self):
        self.run_sync()
        flower = Product.objects.get(external_id=ITEM_ID)
        inv = InventoryItem.objects.get(product=flower)
        self.assertEqual(inv.quantity, 7)  # только вариант с relationship.item
        self.assertEqual(inv.store.external_id, STORE_ID)

    def test_orders_and_customers_are_mirrored(self):
        self.run_sync()
        self.assertTrue(PosifloraRecord.objects.filter(entity="order", external_id="order-1").exists())
        self.assertTrue(
            PosifloraRecord.objects.filter(entity="customer", external_id="customer-1").exists()
        )

    def test_incremental_skips_unchanged(self):
        self.run_sync()
        results = self.run_sync(full=False)
        by_entity = {r.entity: r for r in results}
        self.assertEqual(by_entity["bouquets"].created, 0)
        self.assertEqual(by_entity["bouquets"].updated, 0)
        self.assertGreater(by_entity["bouquets"].skipped, 0)
        self.assertEqual(Product.objects.count(), 2)

    def test_resync_updates_price(self):
        self.run_sync()
        Product.objects.filter(external_id=SPEC_ID).update(price="1.00")
        self.run_sync()
        self.assertEqual(str(Product.objects.get(external_id=SPEC_ID).price), "3500.00")

    def test_sync_does_not_overwrite_manual_bestseller_and_new(self):
        """bestseller/is_new — ручные поля витрины, синхронизация их не трогает."""
        Product.objects.all().delete()
        self.run_sync()
        Product.objects.filter(external_id=SPEC_ID).update(bestseller=True, is_new=True)
        self.run_sync(full=True)
        product = Product.objects.get(external_id=SPEC_ID)
        self.assertTrue(product.bestseller)
        self.assertTrue(product.is_new)

    def test_sync_state_saved(self):
        self.run_sync()
        state = PosifloraSyncState.objects.get(entity=PosifloraSyncState.Entity.BOUQUETS)
        self.assertIsNotNone(state.last_synced_at)
        self.assertIsNotNone(state.cursor)
        self.assertEqual(state.last_error, "")
