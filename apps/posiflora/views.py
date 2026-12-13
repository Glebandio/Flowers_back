from django.conf import settings
from django.utils import timezone
from rest_framework import mixins, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.common.permissions import IsStaffUser

from .client import PosifloraAuthError, PosifloraClient, PosifloraError
from .models import PosifloraRecord, PosifloraSyncState
from .serializers import PosifloraRecordSerializer, PosifloraSyncStateSerializer
from .sync import PosifloraSyncer


class PosifloraSyncStateViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    """Статус синхронизации по каждой сущности + запуск вручную из админки."""

    queryset = PosifloraSyncState.objects.all()
    serializer_class = PosifloraSyncStateSerializer
    permission_classes = [IsStaffUser]

    @action(detail=False, methods=["post"], url_path="run")
    def run_sync(self, request):
        entities = request.data.get("entities") or settings.POSIFLORA_SYNC_ENTITIES
        full = bool(request.data.get("full", False))

        if not settings.POSIFLORA_DOMAIN or not settings.POSIFLORA_API_KEY:
            return Response(
                {"detail": "Не заданы POSIFLORA_DOMAIN и/или POSIFLORA_API_KEY."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            syncer = PosifloraSyncer(full=full)
            results = syncer.run(list(entities))
        except PosifloraError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_502_BAD_GATEWAY)

        return Response(
            {
                "full": full,
                "results": [r.as_dict() for r in results],
            }
        )


class PosifloraRecordViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    """Сырые записи (заказы/клиенты) из Posiflora."""

    queryset = PosifloraRecord.objects.all()
    serializer_class = PosifloraRecordSerializer
    permission_classes = [IsStaffUser]
    filterset_fields = ("entity", "external_id")
    search_fields = ("external_id", "attributes")
    ordering_fields = ("external_updated_at", "updated_at")


class PosifloraHealthView(APIView):
    """Проверка доступности API Posiflora с текущим ключом."""

    permission_classes = [IsStaffUser]

    def get(self, request):
        if not settings.POSIFLORA_DOMAIN or not settings.POSIFLORA_API_KEY:
            return Response(
                {"ok": False, "detail": "Не заданы POSIFLORA_DOMAIN и/или POSIFLORA_API_KEY."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        try:
            client = PosifloraClient()
            payload = client.get("/v1/stores", params={"page[size]": 1, "page[number]": 1})
        except PosifloraAuthError as exc:
            return Response({"ok": False, "detail": str(exc)}, status=status.HTTP_401_UNAUTHORIZED)
        except PosifloraError as exc:
            return Response({"ok": False, "detail": str(exc)}, status=status.HTTP_502_BAD_GATEWAY)

        total = (payload.get("meta") or {}).get("total")
        return Response({"ok": True, "stores_total": total, "checked_at": timezone.now()})
