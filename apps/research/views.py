from django.db.models import Count, OuterRef, Subquery
from rest_framework import decorators, permissions, response, viewsets

from apps.common.permissions import IsOwnerOrReadOnly
from apps.research.models import ResearchExecution, ResearchProject
from apps.research.serializers import ResearchExecutionSerializer, ResearchProjectSerializer
from apps.research.services import start_research


class ResearchProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ResearchProjectSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]

    def get_queryset(self):
        latest_execution_status = ResearchExecution.objects.filter(project=OuterRef("pk")).order_by("-created_at").values("status")[:1]
        return (
            ResearchProject.objects.filter(user=self.request.user)
            .annotate(execution_count=Count("executions", distinct=True))
            .annotate(latest_status=Subquery(latest_execution_status))
            .order_by("-created_at")
        )

    def perform_create(self, serializer):
        serializer.save(user=self.request.user, status=ResearchProject.Status.DRAFT)

    @decorators.action(detail=True, methods=["post"])
    def run_research(self, request, pk=None):
        project = self.get_object()
        execution = start_research(project)
        return response.Response({"execution_id": execution.id, "status": "queued"})


class ResearchExecutionViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ResearchExecutionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return ResearchExecution.objects.filter(project__user=self.request.user).select_related("project")
