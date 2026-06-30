from django.contrib import admin

from .models import BouquetRequest


@admin.register(BouquetRequest)
class BouquetRequestAdmin(admin.ModelAdmin):
    list_display = ("customer_name", "phone", "product", "quantity", "status", "budget", "created_at")
    list_filter = ("status", "product", "created_at")
    search_fields = ("customer_name", "phone", "comment", "product__name")
