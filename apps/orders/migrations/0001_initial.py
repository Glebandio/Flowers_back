from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="BouquetRequest",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("customer_name", models.CharField(max_length=160, verbose_name="Имя клиента")),
                ("phone", models.CharField(max_length=40, verbose_name="Телефон")),
                ("comment", models.TextField(verbose_name="Пожелания к букету")),
                ("budget", models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True, verbose_name="Бюджет")),
                ("preferred_pickup_at", models.DateTimeField(blank=True, null=True, verbose_name="Желаемая дата получения")),
                ("photo", models.ImageField(blank=True, null=True, upload_to="bouquet_requests/", verbose_name="Фото-пример")),
                (
                    "status",
                    models.CharField(
                        choices=[
                            ("new", "Новая"),
                            ("in_progress", "В работе"),
                            ("approved", "Согласована"),
                            ("done", "Выполнена"),
                            ("cancelled", "Отменена"),
                        ],
                        default="new",
                        max_length=20,
                        verbose_name="Статус",
                    ),
                ),
                ("admin_note", models.TextField(blank=True, verbose_name="Заметка администратора")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Создана")),
                ("updated_at", models.DateTimeField(auto_now=True, verbose_name="Обновлена")),
                (
                    "user",
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.SET_NULL,
                        related_name="bouquet_requests",
                        to=settings.AUTH_USER_MODEL,
                        verbose_name="Пользователь",
                    ),
                ),
            ],
            options={
                "verbose_name": "Заявка на букет",
                "verbose_name_plural": "Заявки на букеты",
                "ordering": ["-created_at"],
            },
        ),
    ]
