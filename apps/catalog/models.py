from django.db import models


class ProductType(models.TextChoices):
    FLOWER = "flower", "Цветок поштучно"
    BOUQUET = "bouquet", "Букет"
    OTHER = "other", "Другой товар"


class Category(models.Model):
    name = models.CharField("Название", max_length=120, unique=True)
    slug = models.SlugField("Slug", max_length=140, unique=True)
    external_id = models.CharField(
        "ID в Posiflora",
        max_length=64,
        blank=True,
        null=True,
        unique=True,
        db_index=True,
    )
    is_active = models.BooleanField("Активна", default=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name


class FilterGroup(models.Model):
    name = models.CharField("Название", max_length=120)
    slug = models.SlugField("Slug", max_length=140, unique=True)
    is_active = models.BooleanField("Активна", default=True)
    sort_order = models.PositiveIntegerField("Порядок", default=100)
    class Meta:
        ordering = ["sort_order", "name"]
        verbose_name = "Группа фильтров"
        verbose_name_plural = "Группы фильтров"
    def __str__(self):
        return self.name


class FilterOption(models.Model):
    group = models.ForeignKey(
        FilterGroup,
        verbose_name="Группа",
        related_name="options",
        on_delete=models.CASCADE,
    )
    name = models.CharField("Название", max_length=120)
    slug = models.SlugField("Slug", max_length=160)
    is_active = models.BooleanField("Активна", default=True)
    sort_order = models.PositiveIntegerField("Порядок", default=100)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["group", "slug"], name="unique_filter_option_group_slug")
        ]
        ordering = ["group__sort_order", "sort_order", "name"]
        verbose_name = "Значение фильтра"
        verbose_name_plural = "Значения фильтров"

    def __str__(self):
        return f"{self.group}: {self.name}"


class Product(models.Model):
    name = models.CharField("Название", max_length=180)
    slug = models.SlugField("Slug", max_length=200, unique=True)
    external_id = models.CharField(
        "ID в Posiflora",
        max_length=64,
        blank=True,
        null=True,
        unique=True,
        db_index=True,
    )
    product_type = models.CharField("Тип", max_length=20, choices=ProductType.choices)
    category = models.ForeignKey(
        Category,
        verbose_name="Категория",
        related_name="products",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    categories = models.ManyToManyField(
        Category,
        verbose_name="Категории",
        related_name="catalog_products",
        blank=True,
    )
    filter_options = models.ManyToManyField(
        FilterOption,
        verbose_name="Фильтры",
        related_name="products",
        blank=True,
    )
    description = models.TextField("Описание", blank=True)
    price = models.DecimalField("Цена", max_digits=10, decimal_places=2)
    image = models.ImageField("Фото", upload_to="products/", blank=True, null=True)
    external_image_url = models.URLField(
        "Ссылка на фото (Posiflora)", max_length=500, blank=True, default=""
    )
    external_updated_at = models.DateTimeField(
        "Обновлено в Posiflora", blank=True, null=True
    )
    bestseller = models.BooleanField(
        "Бестселлер",
        default=False,
        help_text="Ручное поле: меняется только в админке, из Posiflora не импортируется.",
    )
    is_new = models.BooleanField(
        "Новинка",
        default=False,
        help_text="Ручное поле: меняется только в админке, из Posiflora не импортируется.",
    )
    is_active = models.BooleanField("Активен", default=True)
    created_at = models.DateTimeField("Создан", auto_now_add=True)
    updated_at = models.DateTimeField("Обновлен", auto_now=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Товар"
        verbose_name_plural = "Товары"

    def __str__(self):
        return self.name


class StoreLocation(models.Model):
    name = models.CharField("Название точки", max_length=160)
    address = models.CharField("Адрес", max_length=255)
    phone = models.CharField("Телефон", max_length=40, blank=True)
    external_id = models.CharField(
        "ID в Posiflora",
        max_length=64,
        blank=True,
        null=True,
        unique=True,
        db_index=True,
    )
    is_active = models.BooleanField("Активна", default=True)
    class Meta:
        ordering = ["name"]
        verbose_name = "Точка продаж"
        verbose_name_plural = "Точки продаж"
    def __str__(self):
        return self.name


class InventoryItem(models.Model):
    product = models.ForeignKey(
        Product,
        verbose_name="Товар",
        related_name="inventory_items",
        on_delete=models.CASCADE,
    )
    store = models.ForeignKey(
        StoreLocation,
        verbose_name="Точка",
        related_name="inventory_items",
        on_delete=models.CASCADE,
    )
    quantity = models.PositiveIntegerField("Количество", default=0)
    low_stock_threshold = models.PositiveIntegerField("Порог малого остатка", default=5)
    updated_at = models.DateTimeField("Обновлен", auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["product", "store"], name="unique_product_store")
        ]
        ordering = ["store__name", "product__name"]
        verbose_name = "Остаток"
        verbose_name_plural = "Остатки"

    def __str__(self):
        return f"{self.product} - {self.store}: {self.quantity}"


