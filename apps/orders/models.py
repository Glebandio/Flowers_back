from django.conf import settings
from django.db import models


class BouquetRequest(models.Model):
    class Status(models.TextChoices):
        NEW = "new", "Новая"
        IN_PROGRESS = "in_progress", "В работе"
        APPROVED = "approved", "Согласована"
        DONE = "done", "Выполнена"
        CANCELLED = "cancelled", "Отменена"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name="Пользователь",
        related_name="bouquet_requests",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    product = models.ForeignKey(
        "catalog.Product",
        verbose_name="Товар",
        related_name="bouquet_requests",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    quantity = models.PositiveIntegerField("Количество", default=1)
    customer_name = models.CharField("Имя клиента", max_length=160)
    phone = models.CharField("Телефон", max_length=40)
    comment = models.TextField("Пожелания к букету")
    budget = models.DecimalField("Бюджет", max_digits=10, decimal_places=2, null=True, blank=True)
    preferred_pickup_at = models.DateTimeField("Желаемая дата получения", null=True, blank=True)
    photo = models.ImageField("Фото-пример", upload_to="bouquet_requests/", blank=True, null=True)
    status = models.CharField("Статус", max_length=20, choices=Status.choices, default=Status.NEW)
    admin_note = models.TextField("Заметка администратора", blank=True)
    created_at = models.DateTimeField("Создана", auto_now_add=True)
    updated_at = models.DateTimeField("Обновлена", auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Заявка на букет"
        verbose_name_plural = "Заявки на букеты"

    def __str__(self):
        return f"{self.customer_name} - {self.get_status_display()}"
