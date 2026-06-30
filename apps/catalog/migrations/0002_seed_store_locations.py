from django.db import migrations


def create_store_locations(apps, schema_editor):
    StoreLocation = apps.get_model("catalog", "StoreLocation")
    StoreLocation.objects.get_or_create(
        name="Точка 1",
        defaults={"address": "Укажите адрес первой точки", "phone": ""},
    )
    StoreLocation.objects.get_or_create(
        name="Точка 2",
        defaults={"address": "Укажите адрес второй точки", "phone": ""},
    )


def delete_store_locations(apps, schema_editor):
    StoreLocation = apps.get_model("catalog", "StoreLocation")
    StoreLocation.objects.filter(name__in=["Точка 1", "Точка 2"]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("catalog", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(create_store_locations, delete_store_locations),
    ]
