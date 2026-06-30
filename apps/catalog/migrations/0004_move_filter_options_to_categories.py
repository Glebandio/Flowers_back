from django.db import migrations
from django.utils.text import slugify


def unique_slug(Category, base_name):
    base_slug = slugify(base_name, allow_unicode=True) or "category"
    slug = base_slug
    index = 2
    while Category.objects.filter(slug=slug).exists():
        slug = f"{base_slug}-{index}"
        index += 1
    return slug


def move_filter_options_to_categories(apps, schema_editor):
    Category = apps.get_model("catalog", "Category")
    FilterOption = apps.get_model("catalog", "FilterOption")
    Product = apps.get_model("catalog", "Product")

    option_category_ids = {}
    for option in FilterOption.objects.all():
        category = Category.objects.filter(name=option.name).first()
        if category is None:
            category = Category.objects.create(
                name=option.name,
                slug=unique_slug(Category, option.name),
                is_active=option.is_active,
            )
        option_category_ids[option.id] = category.id

    for product in Product.objects.prefetch_related("filter_options", "categories"):
        if product.category_id:
            product.categories.add(product.category_id)
        for option in product.filter_options.all():
            category_id = option_category_ids.get(option.id)
            if category_id:
                product.categories.add(category_id)


class Migration(migrations.Migration):
    dependencies = [
        ("catalog", "0003_filters_product_content_fields"),
    ]

    operations = [
        migrations.RunPython(move_filter_options_to_categories, migrations.RunPython.noop),
    ]
