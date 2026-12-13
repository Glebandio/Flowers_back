from django.db.models import Sum
from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.analytics.models import AnalyticsEvent
from apps.common.permissions import IsStaffUser

from .models import Category, FilterGroup, FilterOption, InventoryItem, Product, StoreLocation
from .serializers import (
    CategorySerializer,
    FilterGroupSerializer,
    FilterOptionSerializer,
    InventoryItemSerializer,
    ProductSerializer,
    StoreLocationSerializer,
)


class PublicCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.filter(is_active=True)
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = "slug"


class PublicProductViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Product.objects.filter(is_active=True).select_related("category").prefetch_related(
        "categories", "filter_options__group", "inventory_items__store"
    )
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = "slug"
    filterset_fields = ("product_type", "category__slug", "categories__slug", "filter_options__slug", "bestseller", "is_new")
    search_fields = ("name", "description")
    ordering_fields = ("name", "price", "created_at")

    def retrieve(self, request, *args, **kwargs):
        response = super().retrieve(request, *args, **kwargs)
        product = self.get_object()
        AnalyticsEvent.objects.create(
            event_type=AnalyticsEvent.EventType.PRODUCT_VIEW,
            product=product,
            user=request.user if request.user.is_authenticated else None,
            ip_address=self._client_ip(request),
            user_agent=request.META.get("HTTP_USER_AGENT", "")[:500],
        )
        return response

    def _client_ip(self, request):
        forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
        if forwarded_for:
            return forwarded_for.split(",")[0].strip()
        return request.META.get("REMOTE_ADDR")


class PublicStoreLocationViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = StoreLocation.objects.filter(is_active=True)
    serializer_class = StoreLocationSerializer
    permission_classes = [permissions.AllowAny]


class PublicFilterGroupViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = FilterGroup.objects.filter(is_active=True).prefetch_related("options")
    serializer_class = FilterGroupSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = "slug"


class AdminCategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsStaffUser]
    lookup_field = "slug"
    search_fields = ("name",)


class AdminProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().select_related("category").prefetch_related(
        "categories", "filter_options__group", "inventory_items__store"
    )
    serializer_class = ProductSerializer
    permission_classes = [IsStaffUser]
    lookup_field = "slug"
    filterset_fields = ("product_type", "category", "categories", "filter_options", "is_active", "bestseller", "is_new")
    search_fields = ("name", "description")
    ordering_fields = ("name", "price", "created_at", "updated_at")

    @action(detail=True, methods=["get"])
    def stock(self, request, slug=None):
        product = self.get_object()
        total = product.inventory_items.aggregate(total=Sum("quantity"))["total"] or 0
        serializer = InventoryItemSerializer(product.inventory_items.select_related("store"), many=True)
        return Response({"total_quantity": total, "by_store": serializer.data})

    @action(detail=True, methods=["patch"], url_path="showcase-flags")
    def showcase_flags(self, request, slug=None):
        """Быстрое переключение ручных флагов витрины: bestseller / is_new.

        Отдельный эндпоинт, чтобы из React-админки не отправлять весь объект товара.
        """
        product = self.get_object()
        allowed = {"bestseller", "is_new"}
        updates = {field: request.data[field] for field in allowed if field in request.data}
        if not updates:
            return Response(
                {"detail": "Передайте хотя бы одно из полей: bestseller, is_new."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        for field, value in updates.items():
            setattr(product, field, bool(value))
        product.save(update_fields=list(updates.keys()) + ["updated_at"])
        return Response(ProductSerializer(product, context={"request": request}).data)


class AdminInventoryViewSet(viewsets.ModelViewSet):
    queryset = InventoryItem.objects.select_related("product", "store")
    serializer_class = InventoryItemSerializer
    permission_classes = [IsStaffUser]
    filterset_fields = ("product", "store")
    search_fields = ("product__name", "store__name")
    ordering_fields = ("quantity", "updated_at")


class AdminStoreLocationViewSet(viewsets.ModelViewSet):
    queryset = StoreLocation.objects.all()
    serializer_class = StoreLocationSerializer
    permission_classes = [IsStaffUser]
    search_fields = ("name", "address")


class AdminFilterGroupViewSet(viewsets.ModelViewSet):
    queryset = FilterGroup.objects.prefetch_related("options")
    serializer_class = FilterGroupSerializer
    permission_classes = [IsStaffUser]
    lookup_field = "slug"
    search_fields = ("name",)
    ordering_fields = ("sort_order", "name")


class AdminFilterOptionViewSet(viewsets.ModelViewSet):
    queryset = FilterOption.objects.select_related("group")
    serializer_class = FilterOptionSerializer
    permission_classes = [IsStaffUser]
    filterset_fields = ("group", "is_active")
    search_fields = ("name", "group__name")
    ordering_fields = ("sort_order", "name")
