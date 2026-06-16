from django.db import transaction
from django.utils import timezone

from apps.ai.client import get_ai_client
from apps.ai.prompts import competitor_prompt, report_prompt, swot_prompt, trend_prompt
from apps.analysis.services import build_competitor_research, build_market_trends, build_swot_analysis
from apps.research.models import ResearchExecution, ResearchProject
from apps.reports.services import build_executive_report


class ResearchOrchestrator:
    def __init__(self, ai_client=None) -> None:
        self.ai_client = ai_client or get_ai_client()

    @transaction.atomic
    def create_project(self, user, data: dict) -> ResearchProject:
        return ResearchProject.objects.create(user=user, **data)

    @transaction.atomic
    def start_execution(self, project: ResearchProject) -> ResearchExecution:
        execution = ResearchExecution.objects.create(
            project=project,
            status=ResearchExecution.Status.RUNNING,
            input_snapshot={
                "name": project.name,
                "website": project.website,
                "idea_description": project.idea_description,
                "industry": project.industry,
            },
            started_at=timezone.now(),
            ai_provider=self.ai_client.provider,
            ai_model=self.ai_client.model,
        )
        project.status = ResearchProject.Status.RUNNING
        project.save(update_fields=["status", "updated_at"])
        return execution

    def run_full_research(self, execution: ResearchExecution) -> ResearchExecution:
        project = execution.project
        build_competitor_research(project, execution, self.ai_client)
        build_market_trends(project, execution, self.ai_client)
        build_swot_analysis(project, execution, self.ai_client)
        build_executive_report(project, execution, self.ai_client)
        execution.status = ResearchExecution.Status.COMPLETED
        execution.completed_at = timezone.now()
        execution.summary = "Research pipeline completed successfully."
        execution.save(update_fields=["status", "completed_at", "summary", "updated_at"])
        project.status = ResearchProject.Status.COMPLETED
        project.save(update_fields=["status", "updated_at"])
        return execution


@transaction.atomic
def start_research(project: ResearchProject) -> ResearchExecution:
    orchestrator = ResearchOrchestrator()
    execution = orchestrator.start_execution(project)

    from apps.research.tasks import launch_full_research_task

    launch_full_research_task.delay(project.id)
    return execution
