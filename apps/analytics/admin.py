from django.contrib import admin

from .models import AnalyticsEvent


@admin.register(AnalyticsEvent)
class AnalyticsEventAdmin(admin.ModelAdmin):
    list_display = ("event_type", "product", "user", "ip_address", "created_at")
    list_filter = ("event_type", "created_at")
    search_fields = ("product__name", "ip_address", "user_agent")
