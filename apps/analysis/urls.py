from rest_framework.routers import DefaultRouter

from apps.analysis.views import CompetitorViewSet, MarketTrendViewSet, SWOTAnalysisViewSet

router = DefaultRouter()
router.register(r"competitors", CompetitorViewSet, basename="competitors")
router.register(r"trends", MarketTrendViewSet, basename="trends")
router.register(r"swot", SWOTAnalysisViewSet, basename="swot")

urlpatterns = router.urls
