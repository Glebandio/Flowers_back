from django.db import migrations, models


def seed_content(apps, schema_editor):
    PageContent = apps.get_model("content", "PageContent")
    PromoBlock = apps.get_model("content", "PromoBlock")
    Advantage = apps.get_model("content", "Advantage")

    pages = {
        "home": ("НЕ БУКЕТ", "Цветы без шаблонов", "Собираем цветы как личное сообщение: точно, красиво, без случайных решений."),
        "catalog": ("Выберите свой НЕ БУКЕТ", "Каталог", "Фильтруйте по типу, категории, настроению, поводу, цене и другим параметрам."),
        "delivery": ("Привезем красиво и вовремя", "Доставка", "Доставка работает ежедневно. Для индивидуальных букетов лучше оставить заявку заранее."),
        "about": ("НЕ БУКЕТ - это цветы с интонацией", "О нас", "Мы делаем композиции, которые не выглядят случайными."),
    }
    for slug, (title, subtitle, body) in pages.items():
        PageContent.objects.get_or_create(slug=slug, defaults={"title": title, "subtitle": subtitle, "body": body})

    promo = [
        ("hero", "НЕ БУКЕТ", "Собираем цветы как личное сообщение: точно, красиво, без шаблонов.", "В каталог", "/catalog", "https://images.unsplash.com/photo-1468327768560-75b778cbb551?auto=format&fit=crop&w=1800&q=80", 10),
        ("hero", "Цветы с характером", "Готовые букеты, редкие сочетания и композиции по фото для важных моментов.", "Смотреть каталог", "/catalog", "https://images.unsplash.com/photo-1487070183336-b863922373d4?auto=format&fit=crop&w=1800&q=80", 20),
        ("hero", "Две точки. Один стиль.", "Проверяйте наличие, выбирайте точку и заказывайте свежие композиции каждый день.", "Выбрать букет", "/catalog", "https://images.unsplash.com/photo-1561181286-d3fee7d55364?auto=format&fit=crop&w=1800&q=80", 30),
        ("full_width", "Каждая композиция звучит по-своему", "Мы любим смелые формы, глубокие оттенки и букеты для конкретного человека.", "", "", "https://images.unsplash.com/photo-1455659817273-f96807779a8a?auto=format&fit=crop&w=1800&q=80", 10),
    ]
    for placement, title, subtitle, button_text, button_url, image_url, sort_order in promo:
        PromoBlock.objects.get_or_create(
            placement=placement,
            title=title,
            defaults={
                "subtitle": subtitle,
                "button_text": button_text,
                "button_url": button_url,
                "external_image_url": image_url,
                "sort_order": sort_order,
            },
        )

    advantages = [
        ("Собираем не по шаблону", "Каждый букет адаптируем под повод, оттенки, настроение и бюджет.", "https://images.unsplash.com/photo-1531120364508-a6b656c3e78f?auto=format&fit=crop&w=900&q=80", 10),
        ("Фото перед отправкой", "Покажем результат до доставки, чтобы вы видели композицию заранее.", "https://images.unsplash.com/photo-1533616688419-b7a585564566?auto=format&fit=crop&w=900&q=80", 20),
        ("Свежие поставки", "Работаем с остатками по точкам и быстро обновляем витрину.", "https://images.unsplash.com/photo-1567696153798-9111f9cd3d0d?auto=format&fit=crop&w=900&q=80", 30),
    ]
    for title, text, image_url, sort_order in advantages:
        Advantage.objects.get_or_create(
            title=title,
            defaults={"text": text, "external_image_url": image_url, "sort_order": sort_order},
        )


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Advantage",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=160, verbose_name="Заголовок")),
                ("text", models.TextField(verbose_name="Текст")),
                ("image", models.ImageField(blank=True, null=True, upload_to="advantages/", verbose_name="Изображение")),
                ("external_image_url", models.URLField(blank=True, verbose_name="Внешняя картинка")),
                ("is_active", models.BooleanField(default=True, verbose_name="Активно")),
                ("sort_order", models.PositiveIntegerField(default=100, verbose_name="Порядок")),
            ],
            options={"verbose_name": "Преимущество", "verbose_name_plural": "Преимущества", "ordering": ["sort_order", "id"]},
        ),
        migrations.CreateModel(
            name="PageContent",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("slug", models.CharField(choices=[("home", "Главная"), ("catalog", "Каталог"), ("delivery", "Доставка"), ("about", "О нас")], max_length=40, unique=True, verbose_name="Страница")),
                ("title", models.CharField(max_length=220, verbose_name="Заголовок")),
                ("subtitle", models.CharField(blank=True, max_length=255, verbose_name="Подзаголовок")),
                ("body", models.TextField(blank=True, verbose_name="Текст")),
                ("image", models.ImageField(blank=True, null=True, upload_to="pages/", verbose_name="Изображение")),
                ("is_active", models.BooleanField(default=True, verbose_name="Активна")),
                ("updated_at", models.DateTimeField(auto_now=True, verbose_name="Обновлена")),
            ],
            options={"verbose_name": "Контент страницы", "verbose_name_plural": "Контент страниц", "ordering": ["slug"]},
        ),
        migrations.CreateModel(
            name="PromoBlock",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("placement", models.CharField(choices=[("hero", "Главный слайдер"), ("full_width", "Полноэкранный баннер")], max_length=30, verbose_name="Размещение")),
                ("title", models.CharField(max_length=220, verbose_name="Заголовок")),
                ("subtitle", models.TextField(blank=True, verbose_name="Подзаголовок")),
                ("button_text", models.CharField(blank=True, max_length=80, verbose_name="Текст кнопки")),
                ("button_url", models.CharField(blank=True, max_length=180, verbose_name="Ссылка кнопки")),
                ("image", models.ImageField(blank=True, null=True, upload_to="promo/", verbose_name="Изображение")),
                ("external_image_url", models.URLField(blank=True, verbose_name="Внешняя картинка")),
                ("is_active", models.BooleanField(default=True, verbose_name="Активен")),
                ("sort_order", models.PositiveIntegerField(default=100, verbose_name="Порядок")),
            ],
            options={"verbose_name": "Промо-блок", "verbose_name_plural": "Промо-блоки", "ordering": ["placement", "sort_order", "id"]},
        ),
        migrations.RunPython(seed_content, migrations.RunPython.noop),
    ]
