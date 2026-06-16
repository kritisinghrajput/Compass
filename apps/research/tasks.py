from celery import shared_task

from apps.research.models import ResearchExecution, ResearchProject
from apps.research.services import ResearchOrchestrator


@shared_task

def create_research_project_task(user_id: int, payload: dict) -> int:
    from django.contrib.auth import get_user_model

    User = get_user_model()
    user = User.objects.get(id=user_id)
    orchestrator = ResearchOrchestrator()
    project = orchestrator.create_project(user=user, data=payload)
    return project.id


@shared_task

def run_research_execution_task(execution_id: int) -> int:
    execution = ResearchExecution.objects.select_related("project", "project__user").get(id=execution_id)
    orchestrator = ResearchOrchestrator()
    orchestrator.run_full_research(execution)
    return execution.id


@shared_task

def launch_full_research_task(project_id: int) -> int:
    project = ResearchProject.objects.get(id=project_id)
    orchestrator = ResearchOrchestrator()
    execution = orchestrator.start_execution(project)
    orchestrator.run_full_research(execution)
    return execution.id
