from rest_framework import serializers

from .models import PosifloraRecord, PosifloraSyncState


class PosifloraSyncStateSerializer(serializers.ModelSerializer):
    entity_display = serializers.CharField(source="get_entity_display", read_only=True)
    is_configured = serializers.SerializerMethodField()

    class Meta:
        model = PosifloraSyncState
        fields = (
            "id",
            "entity",
            "entity_display",
            "last_synced_at",
            "cursor",
            "items_created",
            "items_updated",
            "last_error",
            "updated_at",
            "is_configured",
        )

    def get_is_configured(self, obj):
        from django.conf import settings

        return bool(settings.POSIFLORA_DOMAIN and settings.POSIFLORA_API_KEY)


class PosifloraRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = PosifloraRecord
        fields = (
            "id",
            "entity",
            "external_id",
            "attributes",
            "external_updated_at",
            "updated_at",
        )
