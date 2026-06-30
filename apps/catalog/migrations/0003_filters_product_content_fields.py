from django.db import migrations, models
import django.db.models.deletion


def seed_filters(apps, schema_editor):
    FilterGroup = apps.get_model("catalog", "FilterGroup")
    FilterOption = apps.get_model("catalog", "FilterOption")

    groups = {
        "color": ("Цвет", ["розовый", "белый", "бордовый", "желтый", "зеленый", "красный", "пудровый"]),
        "mood": ("Настроение", ["романтичный", "спокойный", "праздничный", "глубокий", "легкий", "минималистичный", "смелый", "воздушный"]),
        "occasion": ("Повод", ["свидание", "день рождения", "юбилей", "вечер", "без повода", "дом", "поздравление", "свадьба"]),
        "size": ("Размер", ["S", "M", "L"]),
    }

    for index, (slug, (name, options)) in enumerate(groups.items(), start=1):
        group, _ = FilterGroup.objects.get_or_create(slug=slug, defaults={"name": name, "sort_order": index * 10})
        for option_index, option_name in enumerate(options, start=1):
            FilterOption.objects.get_or_create(
                group=group,
                slug=option_name,
                defaults={"name": option_name, "sort_order": option_index * 10},
            )


def sync_legacy_categories(apps, schema_editor):
    Product = apps.get_model("catalog", "Product")
    for product in Product.objects.exclude(category__isnull=True):
        product.categories.add(product.category)


class Migration(migrations.Migration):
    dependencies = [
        ("catalog", "0002_seed_store_locations"),
    ]

    operations = [
        migrations.CreateModel(
            name="FilterGroup",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120, verbose_name="Название")),
                ("slug", models.SlugField(max_length=140, unique=True, verbose_name="Slug")),
                ("is_active", models.BooleanField(default=True, verbose_name="Активна")),
                ("sort_order", models.PositiveIntegerField(default=100, verbose_name="Порядок")),
            ],
            options={
                "verbose_name": "Группа фильтров",
                "verbose_name_plural": "Группы фильтров",
                "ordering": ["sort_order", "name"],
            },
        ),
        migrations.CreateModel(
            name="FilterOption",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120, verbose_name="Название")),
                ("slug", models.SlugField(max_length=160, verbose_name="Slug")),
                ("is_active", models.BooleanField(default=True, verbose_name="Активна")),
                ("sort_order", models.PositiveIntegerField(default=100, verbose_name="Порядок")),
                (
                    "group",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="options",
                        to="catalog.filtergroup",
                        verbose_name="Группа",
                    ),
                ),
            ],
            options={
                "verbose_name": "Значение фильтра",
                "verbose_name_plural": "Значения фильтров",
                "ordering": ["group__sort_order", "sort_order", "name"],
            },
        ),
        migrations.AddField(
            model_name="product",
            name="bestseller",
            field=models.BooleanField(default=False, verbose_name="Бестселлер"),
        ),
        migrations.AddField(
            model_name="product",
            name="is_new",
            field=models.BooleanField(default=False, verbose_name="Новинка"),
        ),
        migrations.AddField(
            model_name="product",
            name="categories",
            field=models.ManyToManyField(blank=True, related_name="catalog_products", to="catalog.category", verbose_name="Категории"),
        ),
        migrations.AddField(
            model_name="product",
            name="filter_options",
            field=models.ManyToManyField(blank=True, related_name="products", to="catalog.filteroption", verbose_name="Фильтры"),
        ),
        migrations.AddConstraint(
            model_name="filteroption",
            constraint=models.UniqueConstraint(fields=("group", "slug"), name="unique_filter_option_group_slug"),
        ),
        migrations.RunPython(seed_filters, migrations.RunPython.noop),
        migrations.RunPython(sync_legacy_categories, migrations.RunPython.noop),
    ]
