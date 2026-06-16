from rest_framework.routers import DefaultRouter

from apps.research.views import ResearchExecutionViewSet, ResearchProjectViewSet

router = DefaultRouter()
router.register(r"projects", ResearchProjectViewSet, basename="research-projects")
router.register(r"executions", ResearchExecutionViewSet, basename="research-executions")

urlpatterns = router.urls
