from rest_framework.routers import DefaultRouter

from apps.reports.views import ExecutiveReportViewSet

router = DefaultRouter()
router.register(r"executive", ExecutiveReportViewSet, basename="executive-reports")

urlpatterns = router.urls
