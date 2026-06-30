from django.db.models import Count
from django.utils import timezone
from rest_framework import permissions, serializers, status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.common.permissions import IsStaffUser
from apps.catalog.models import InventoryItem, Product

from .models import AnalyticsEvent
from .serializers import TrackEventSerializer


class TrackEventView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = TrackEventSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        AnalyticsEvent.objects.create(
            event_type=serializer.validated_data["event_type"],
            user=request.user if request.user.is_authenticated else None,
            ip_address=self._client_ip(request),
            user_agent=request.META.get("HTTP_USER_AGENT", "")[:500],
        )
        return Response(status=status.HTTP_204_NO_CONTENT)

    def _client_ip(self, request):
        forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
        if forwarded_for:
            return forwarded_for.split(",")[0].strip()
        return request.META.get("REMOTE_ADDR")


class AdminAnalyticsView(APIView):
    permission_classes = [IsStaffUser]

    def get(self, request):
        days = self._days(request)
        since = timezone.now() - timezone.timedelta(days=days)
        events = AnalyticsEvent.objects.filter(created_at__gte=since)

        top_products = (
            events.filter(event_type=AnalyticsEvent.EventType.PRODUCT_VIEW, product__isnull=False)
            .values("product_id", "product__name", "product__slug")
            .annotate(views=Count("id"))
            .order_by("-views")[:10]
        )
        inventory = (
            InventoryItem.objects.select_related("product", "store")
            .values("store_id", "store__name", "product_id", "product__name", "quantity")
            .order_by("store__name", "product__name")
        )

        return Response(
            {
                "period_days": days,
                "site_visits": events.filter(event_type=AnalyticsEvent.EventType.SITE_VISIT).count(),
                "product_views": events.filter(event_type=AnalyticsEvent.EventType.PRODUCT_VIEW).count(),
                "unique_visitors_by_ip": events.exclude(ip_address__isnull=True)
                .values("ip_address")
                .distinct()
                .count(),
                "products_total": Product.objects.count(),
                "top_products": list(top_products),
                "inventory": list(inventory),
            }
        )

    def _days(self, request):
        raw_days = request.query_params.get("days", "30")
        try:
            days = int(raw_days)
        except ValueError as exc:
            raise serializers.ValidationError({"days": "Должно быть целым числом."}) from exc
        return min(max(days, 1), 365)
