from rest_framework import parsers, permissions, viewsets

from apps.common.permissions import IsStaffUser

from .models import BouquetRequest
from .serializers import AdminBouquetRequestSerializer, BouquetRequestSerializer


class PublicBouquetRequestViewSet(viewsets.ModelViewSet):
    serializer_class = BouquetRequestSerializer
    permission_classes = [permissions.AllowAny]
    parser_classes = [parsers.MultiPartParser, parsers.FormParser, parsers.JSONParser]
    http_method_names = ["get", "post", "head", "options"]

    def get_queryset(self):
        if not self.request.user.is_authenticated:
            return BouquetRequest.objects.none()
        return BouquetRequest.objects.select_related("product").filter(user=self.request.user)

    def perform_create(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(user=user)


class AdminBouquetRequestViewSet(viewsets.ModelViewSet):
    queryset = BouquetRequest.objects.select_related("user", "product")
    serializer_class = AdminBouquetRequestSerializer
    permission_classes = [IsStaffUser]
    filterset_fields = ("status", "user")
    search_fields = ("customer_name", "phone", "comment")
    ordering_fields = ("created_at", "updated_at", "preferred_pickup_at")
