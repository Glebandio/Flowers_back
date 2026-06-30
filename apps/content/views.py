from rest_framework import permissions, viewsets
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.common.permissions import IsStaffUser

from .models import Advantage, PageContent, PromoBlock
from .serializers import AdvantageSerializer, PageContentSerializer, PromoBlockSerializer


class PublicSiteContentView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        pages = PageContent.objects.filter(is_active=True)
        promo_blocks = PromoBlock.objects.filter(is_active=True)
        advantages = Advantage.objects.filter(is_active=True)

        return Response(
            {
                "pages": PageContentSerializer(pages, many=True, context={"request": request}).data,
                "promo_blocks": PromoBlockSerializer(promo_blocks, many=True, context={"request": request}).data,
                "advantages": AdvantageSerializer(advantages, many=True, context={"request": request}).data,
            }
        )


class AdminPageContentViewSet(viewsets.ModelViewSet):
    queryset = PageContent.objects.all()
    serializer_class = PageContentSerializer
    permission_classes = [IsStaffUser]
    lookup_field = "slug"


class AdminPromoBlockViewSet(viewsets.ModelViewSet):
    queryset = PromoBlock.objects.all()
    serializer_class = PromoBlockSerializer
    permission_classes = [IsStaffUser]
    filterset_fields = ("placement", "is_active")
    ordering_fields = ("sort_order", "id")


class AdminAdvantageViewSet(viewsets.ModelViewSet):
    queryset = Advantage.objects.all()
    serializer_class = AdvantageSerializer
    permission_classes = [IsStaffUser]
    filterset_fields = ("is_active",)
    ordering_fields = ("sort_order", "id")
