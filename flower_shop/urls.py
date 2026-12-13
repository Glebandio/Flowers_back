from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

from apps.accounts.views import PhoneTokenObtainPairView, RegisterView
from apps.analytics.views import AdminAnalyticsView, TrackEventView
from apps.catalog.views import (
    AdminCategoryViewSet,
    AdminInventoryViewSet,
    AdminProductViewSet,
    AdminStoreLocationViewSet,
    PublicCategoryViewSet,
    PublicProductViewSet,
    PublicStoreLocationViewSet,
)
from apps.content.views import (
    AdminAdvantageViewSet,
    AdminPageContentViewSet,
    AdminPromoBlockViewSet,
    PublicSiteContentView,
)
from apps.orders.views import AdminBouquetRequestViewSet, PublicBouquetRequestViewSet
from apps.posiflora.views import (
    PosifloraHealthView,
    PosifloraRecordViewSet,
    PosifloraSyncStateViewSet,
)

public_router = DefaultRouter()
public_router.register("catalog/categories", PublicCategoryViewSet, basename="public-category")
public_router.register("catalog/products", PublicProductViewSet, basename="public-product")
public_router.register("stores", PublicStoreLocationViewSet, basename="public-store")
public_router.register("bouquet-requests", PublicBouquetRequestViewSet, basename="public-bouquet-request")

admin_router = DefaultRouter()
admin_router.register("catalog/categories", AdminCategoryViewSet, basename="admin-category")
admin_router.register("catalog/products", AdminProductViewSet, basename="admin-product")
admin_router.register("catalog/inventory", AdminInventoryViewSet, basename="admin-inventory")
admin_router.register("stores", AdminStoreLocationViewSet, basename="admin-store")
admin_router.register("bouquet-requests", AdminBouquetRequestViewSet, basename="admin-bouquet-request")
admin_router.register("content/pages", AdminPageContentViewSet, basename="admin-page-content")
admin_router.register("content/promo-blocks", AdminPromoBlockViewSet, basename="admin-promo-block")
admin_router.register("content/advantages", AdminAdvantageViewSet, basename="admin-advantage")
admin_router.register("posiflora/sync-state", PosifloraSyncStateViewSet, basename="admin-posiflora-sync-state")
admin_router.register("posiflora/records", PosifloraRecordViewSet, basename="admin-posiflora-record")

urlpatterns = [
    path("django-admin/", admin.site.urls),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("api/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
    path("api/auth/register/", RegisterView.as_view(), name="register"),
    path("api/auth/token/", PhoneTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/auth/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/user/", include(public_router.urls)),
    path("api/user/site-content/", PublicSiteContentView.as_view(), name="public-site-content"),
    path("api/user/analytics/track/", TrackEventView.as_view(), name="track-event"),
    path("api/admin/", include(admin_router.urls)),
    path("api/admin/analytics/", AdminAnalyticsView.as_view(), name="admin-analytics"),
    path("api/admin/posiflora/health/", PosifloraHealthView.as_view(), name="admin-posiflora-health"),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

