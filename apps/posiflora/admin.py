from django.contrib import admin

from .models import PosifloraRecord, PosifloraSyncState


@admin.register(PosifloraSyncState)
class PosifloraSyncStateAdmin(admin.ModelAdmin):
    list_display = (
        "entity",
        "last_synced_at",
        "cursor",
        "items_created",
        "items_updated",
        "updated_at",
    )
    readonly_fields = ("updated_at",)


@admin.register(PosifloraRecord)
class PosifloraRecordAdmin(admin.ModelAdmin):
    list_display = ("entity", "external_id", "external_updated_at", "updated_at")
    list_filter = ("entity",)
    search_fields = ("external_id",)
    readonly_fields = ("created_at", "updated_at")
