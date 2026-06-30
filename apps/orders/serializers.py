from rest_framework import serializers

from .models import BouquetRequest


class BouquetRequestSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)
    product_slug = serializers.CharField(source="product.slug", read_only=True)
    product_type = serializers.CharField(source="product.product_type", read_only=True)

    class Meta:
        model = BouquetRequest
        fields = (
            "id",
            "user",
            "product",
            "product_name",
            "product_slug",
            "product_type",
            "quantity",
            "customer_name",
            "phone",
            "comment",
            "budget",
            "preferred_pickup_at",
            "photo",
            "status",
            "admin_note",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "user", "product_name", "product_slug", "product_type", "status", "admin_note", "created_at", "updated_at")


class AdminBouquetRequestSerializer(BouquetRequestSerializer):
    class Meta(BouquetRequestSerializer.Meta):
        read_only_fields = ("id", "user", "created_at", "updated_at")
