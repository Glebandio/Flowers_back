from django.contrib import admin

from .models import Category, InventoryItem, Product, StoreLocation


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "is_active")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "product_type", "price", "category", "bestseller", "is_new", "is_active")
    list_filter = ("product_type", "is_active", "bestseller", "is_new", "category", "categories")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name", "description")
    filter_horizontal = ("categories",)


@admin.register(StoreLocation)
class StoreLocationAdmin(admin.ModelAdmin):
    list_display = ("name", "address", "phone", "is_active")
    search_fields = ("name", "address")


@admin.register(InventoryItem)
class InventoryItemAdmin(admin.ModelAdmin):
    list_display = ("product", "store", "quantity", "low_stock_threshold", "updated_at")
    list_filter = ("store",)
    search_fields = ("product__name", "store__name")
