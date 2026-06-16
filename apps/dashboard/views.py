from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count
from django.views.generic import TemplateView

from apps.analysis.models import Competitor, MarketTrend
from apps.research.models import ResearchProject
from apps.reports.models import ExecutiveReport


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = "dashboard/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        projects = ResearchProject.objects.filter(user=user).annotate(
            competitor_count=Count("competitors", distinct=True),
            trend_count=Count("market_trends", distinct=True),
            report_count=Count("executive_reports", distinct=True),
        ).order_by("-created_at")
        context.update(
            {
                "projects": projects,
                "project_count": projects.count(),
                "report_count": ExecutiveReport.objects.filter(project__user=user).count(),
                "competitor_count": Competitor.objects.filter(project__user=user).count(),
                "trend_count": MarketTrend.objects.filter(project__user=user).count(),
                "latest_reports": ExecutiveReport.objects.filter(project__user=user).select_related("project")[:5],
            }
        )
        return context
