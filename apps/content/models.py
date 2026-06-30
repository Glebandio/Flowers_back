from django.db import models


class PageContent(models.Model):
    class PageSlug(models.TextChoices):
        HOME = "home", "Главная"
        CATALOG = "catalog", "Каталог"
        DELIVERY = "delivery", "Доставка"
        ABOUT = "about", "О нас"

    slug = models.CharField("Страница", max_length=40, choices=PageSlug.choices, unique=True)
    title = models.CharField("Заголовок", max_length=220)
    subtitle = models.CharField("Подзаголовок", max_length=255, blank=True)
    body = models.TextField("Текст", blank=True)
    image = models.ImageField("Изображение", upload_to="pages/", blank=True, null=True)
    is_active = models.BooleanField("Активна", default=True)
    updated_at = models.DateTimeField("Обновлена", auto_now=True)

    class Meta:
        ordering = ["slug"]
        verbose_name = "Контент страницы"
        verbose_name_plural = "Контент страниц"

    def __str__(self):
        return self.get_slug_display()


class PromoBlock(models.Model):
    class Placement(models.TextChoices):
        HERO = "hero", "Главный слайдер"
        FULL_WIDTH = "full_width", "Полноэкранный баннер"

    placement = models.CharField("Размещение", max_length=30, choices=Placement.choices)
    title = models.CharField("Заголовок", max_length=220)
    subtitle = models.TextField("Подзаголовок", blank=True)
    button_text = models.CharField("Текст кнопки", max_length=80, blank=True)
    button_url = models.CharField("Ссылка кнопки", max_length=180, blank=True)
    image = models.ImageField("Изображение", upload_to="promo/", blank=True, null=True)
    external_image_url = models.URLField("Внешняя картинка", blank=True)
    is_active = models.BooleanField("Активен", default=True)
    sort_order = models.PositiveIntegerField("Порядок", default=100)

    class Meta:
        ordering = ["placement", "sort_order", "id"]
        verbose_name = "Промо-блок"
        verbose_name_plural = "Промо-блоки"

    def __str__(self):
        return f"{self.get_placement_display()} - {self.title}"


class Advantage(models.Model):
    title = models.CharField("Заголовок", max_length=160)
    text = models.TextField("Текст")
    image = models.ImageField("Изображение", upload_to="advantages/", blank=True, null=True)
    external_image_url = models.URLField("Внешняя картинка", blank=True)
    is_active = models.BooleanField("Активно", default=True)
    sort_order = models.PositiveIntegerField("Порядок", default=100)

    class Meta:
        ordering = ["sort_order", "id"]
        verbose_name = "Преимущество"
        verbose_name_plural = "Преимущества"

    def __str__(self):
        return self.title
