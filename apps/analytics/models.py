from django.conf import settings
from django.db import models


class AnalyticsEvent(models.Model):
    class EventType(models.TextChoices):
        SITE_VISIT = "site_visit", "Визит на сайт"
        PRODUCT_VIEW = "product_view", "Просмотр товара"

    event_type = models.CharField("Тип события", max_length=30, choices=EventType.choices)
    product = models.ForeignKey(
        "catalog.Product",
        verbose_name="Товар",
        related_name="analytics_events",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name="Пользователь",
        related_name="analytics_events",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    ip_address = models.GenericIPAddressField("IP", null=True, blank=True)
    user_agent = models.CharField("User-Agent", max_length=500, blank=True)
    created_at = models.DateTimeField("Создано", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Событие аналитики"
        verbose_name_plural = "События аналитики"

    def __str__(self):
        return f"{self.event_type} at {self.created_at:%Y-%m-%d %H:%M}"
