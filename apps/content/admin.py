from django.contrib import admin

from .models import Advantage, PageContent, PromoBlock


@admin.register(PageContent)
class PageContentAdmin(admin.ModelAdmin):
    list_display = ("slug", "title", "is_active", "updated_at")
    list_filter = ("slug", "is_active")


@admin.register(PromoBlock)
class PromoBlockAdmin(admin.ModelAdmin):
    list_display = ("title", "placement", "is_active", "sort_order")
    list_filter = ("placement", "is_active")
    search_fields = ("title", "subtitle")


@admin.register(Advantage)
class AdvantageAdmin(admin.ModelAdmin):
    list_display = ("title", "is_active", "sort_order")
    list_filter = ("is_active",)
    search_fields = ("title", "text")
