from django.db import models


class PosifloraSyncState(models.Model):
    """Курсор и статистика синхронизации по каждой сущности Posiflora."""

    class Entity(models.TextChoices):
        STORES = "stores", "Точки продаж"
        CATEGORIES = "categories", "Категории"
        BOUQUETS = "bouquets", "Букеты (specifications)"
        INVENTORY_ITEMS = "inventory_items", "Товары (inventory items)"
        STOCK = "stock", "Остатки (specification-variant-items)"
        ORDERS = "orders", "Заказы"
        CUSTOMERS = "customers", "Клиенты"

    entity = models.CharField(
        "Сущность",
        max_length=32,
        choices=Entity.choices,
        unique=True,
    )
    last_synced_at = models.DateTimeField(
        "Последняя успешная синхронизация",
        null=True,
        blank=True,
    )
    # Курсор инкрементальной синхронизации (обычно max(updatedAt) из ответа API)
    cursor = models.DateTimeField(
        "Курсор (по updatedAt)",
        null=True,
        blank=True,
    )
    items_created = models.PositiveIntegerField("Создано", default=0)
    items_updated = models.PositiveIntegerField("Обновлено", default=0)
    last_error = models.TextField("Последняя ошибка", blank=True)
    updated_at = models.DateTimeField("Обновлено", auto_now=True)

    class Meta:
        ordering = ["entity"]
        verbose_name = "Состояние синхронизации"
        verbose_name_plural = "Состояние синхронизации"

    def __str__(self):
        return self.get_entity_display()


class PosifloraRecord(models.Model):
    """Сырое зеркало записей Posiflora, у которых нет прямого аналога в наших моделях.

    Сейчас используется для заказов и клиентов: их структура слишком богата,
    чтобы терять поля, поэтому храним payload целиком как JSON.
    """

    class Entity(models.TextChoices):
        ORDER = "order", "Заказ"
        CUSTOMER = "customer", "Клиент"

    entity = models.CharField("Тип записи", max_length=20, choices=Entity.choices)
    external_id = models.CharField("ID в Posiflora", max_length=64)
    attributes = models.JSONField("Атрибуты", default=dict, blank=True)
    relationships = models.JSONField("Связи", default=dict, blank=True)
    external_updated_at = models.DateTimeField(
        "Дата обновления в Posiflora",
        null=True,
        blank=True,
    )
    raw = models.JSONField("Полный ответ", default=dict, blank=True)
    created_at = models.DateTimeField("Создано", auto_now_add=True)
    updated_at = models.DateTimeField("Обновлено", auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["entity", "external_id"],
                name="unique_posiflora_record",
            )
        ]
        ordering = ["-external_updated_at", "-updated_at"]
        verbose_name = "Запись Posiflora"
        verbose_name_plural = "Записи Posiflora"
        indexes = [
            models.Index(fields=["entity", "external_updated_at"]),
        ]

    def __str__(self):
        return f"{self.get_entity_display()} {self.external_id}"

