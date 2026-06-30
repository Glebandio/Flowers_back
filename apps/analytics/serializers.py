from rest_framework import serializers

from .models import AnalyticsEvent


class TrackEventSerializer(serializers.Serializer):
    event_type = serializers.ChoiceField(choices=[AnalyticsEvent.EventType.SITE_VISIT])


class AnalyticsEventSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)

    class Meta:
        model = AnalyticsEvent
        fields = ("id", "event_type", "product", "product_name", "user", "ip_address", "created_at")
