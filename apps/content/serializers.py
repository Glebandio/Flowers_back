from rest_framework import serializers

from .models import Advantage, PageContent, PromoBlock


class PageContentSerializer(serializers.ModelSerializer):
    page_label = serializers.CharField(source="get_slug_display", read_only=True)

    class Meta:
        model = PageContent
        fields = ("id", "slug", "page_label", "title", "subtitle", "body", "image", "is_active", "updated_at")


class PromoBlockSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = PromoBlock
        fields = (
            "id",
            "placement",
            "title",
            "subtitle",
            "button_text",
            "button_url",
            "image",
            "external_image_url",
            "image_url",
            "is_active",
            "sort_order",
        )

    def get_image_url(self, obj):
        if obj.image:
            request = self.context.get("request")
            url = obj.image.url
            return request.build_absolute_uri(url) if request else url
        return obj.external_image_url


class AdvantageSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = Advantage
        fields = ("id", "title", "text", "image", "external_image_url", "image_url", "is_active", "sort_order")

    def get_image_url(self, obj):
        if obj.image:
            request = self.context.get("request")
            url = obj.image.url
            return request.build_absolute_uri(url) if request else url
        return obj.external_image_url
