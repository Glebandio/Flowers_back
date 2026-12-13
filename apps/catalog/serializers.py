from django.utils.text import slugify
from rest_framework import serializers

from .models import Category, FilterGroup, FilterOption, InventoryItem, Product, StoreLocation


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ("id", "name", "slug", "is_active")
        extra_kwargs = {"slug": {"required": False, "allow_blank": True}}

    def create(self, validated_data):
        if not validated_data.get("slug"):
            validated_data["slug"] = slugify(validated_data["name"], allow_unicode=True)
        product = super().create(validated_data)
        if product.category_id:
            product.categories.add(product.category)
        return product

    def update(self, instance, validated_data):
        product = super().update(instance, validated_data)
        if product.category_id:
            product.categories.add(product.category)
        return product


class StoreLocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = StoreLocation
        fields = ("id", "name", "address", "phone", "is_active")


class FilterOptionSerializer(serializers.ModelSerializer):
    group_name = serializers.CharField(source="group.name", read_only=True)

    class Meta:
        model = FilterOption
        fields = ("id", "group", "group_name", "name", "slug", "is_active", "sort_order")
        extra_kwargs = {"slug": {"required": False, "allow_blank": True}}

    def create(self, validated_data):
        if not validated_data.get("slug"):
            validated_data["slug"] = slugify(validated_data["name"], allow_unicode=True)
        return super().create(validated_data)


class FilterGroupSerializer(serializers.ModelSerializer):
    options = FilterOptionSerializer(many=True, read_only=True)

    class Meta:
        model = FilterGroup
        fields = ("id", "name", "slug", "is_active", "sort_order", "options")
        extra_kwargs = {"slug": {"required": False, "allow_blank": True}}

    def create(self, validated_data):
        if not validated_data.get("slug"):
            validated_data["slug"] = slugify(validated_data["name"], allow_unicode=True)
        return super().create(validated_data)


class InventoryItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)
    store_name = serializers.CharField(source="store.name", read_only=True)
    is_low_stock = serializers.SerializerMethodField()

    class Meta:
        model = InventoryItem
        fields = (
            "id",
            "product",
            "product_name",
            "store",
            "store_name",
            "quantity",
            "low_stock_threshold",
            "is_low_stock",
            "updated_at",
        )

    def get_is_low_stock(self, obj):
        return obj.quantity <= obj.low_stock_threshold


class ProductSerializer(serializers.ModelSerializer):
    inventory = InventoryItemSerializer(source="inventory_items", many=True, read_only=True)
    category_name = serializers.CharField(source="category.name", read_only=True)
    category_names = serializers.SerializerMethodField()
    filter_option_names = serializers.SerializerMethodField()
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = (
            "id",
            "name",
            "slug",
            "product_type",
            "category",
            "category_name",
            "categories",
            "category_names",
            "filter_options",
            "filter_option_names",
            "description",
            "price",
            "image",
            "image_url",
            "external_image_url",
            "bestseller",
            "is_new",
            "is_active",
            "inventory",
            "created_at",
            "updated_at",
        )
        extra_kwargs = {"slug": {"required": False, "allow_blank": True}}

    def get_image_url(self, obj):
        """Итоговый URL картинки: загруженная вручную важнее импортированной из Posiflora."""
        if obj.image:
            request = self.context.get("request")
            return request.build_absolute_uri(obj.image.url) if request else obj.image.url
        return obj.external_image_url or ""

    def create(self, validated_data):
        if not validated_data.get("slug"):
            validated_data["slug"] = slugify(validated_data["name"], allow_unicode=True)
        return super().create(validated_data)

    def get_category_names(self, obj):
        return [category.name for category in obj.categories.all()]

    def get_filter_option_names(self, obj):
        return [option.name for option in obj.filter_options.select_related("group")]
