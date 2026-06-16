from rest_framework import permissions, viewsets

from apps.analysis.models import Competitor, MarketTrend, SWOTAnalysis
from apps.analysis.serializers import CompetitorSerializer, MarketTrendSerializer, SWOTAnalysisSerializer


class CompetitorViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = CompetitorSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Competitor.objects.filter(project__user=self.request.user).select_related("project", "execution")


class MarketTrendViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = MarketTrendSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return MarketTrend.objects.filter(project__user=self.request.user).select_related("project", "execution")


class SWOTAnalysisViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = SWOTAnalysisSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return SWOTAnalysis.objects.filter(project__user=self.request.user).select_related("project", "execution")
