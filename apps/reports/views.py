from rest_framework import permissions, viewsets

from apps.reports.models import ExecutiveReport
from apps.reports.serializers import ExecutiveReportSerializer


class ExecutiveReportViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ExecutiveReportSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return ExecutiveReport.objects.filter(project__user=self.request.user).select_related("project", "execution")
