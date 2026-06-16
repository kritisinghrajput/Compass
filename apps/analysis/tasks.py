from celery import shared_task

from apps.analysis.services import build_competitor_research, build_market_trends, build_swot_analysis
from apps.research.models import ResearchExecution


@shared_task

def generate_competitor_research_task(execution_id: int) -> int:
    execution = ResearchExecution.objects.select_related("project").get(id=execution_id)
    build_competitor_research(execution.project, execution)
    return execution_id


@shared_task

def generate_market_trends_task(execution_id: int) -> int:
    execution = ResearchExecution.objects.select_related("project").get(id=execution_id)
    build_market_trends(execution.project, execution)
    return execution_id


@shared_task

def generate_swot_analysis_task(execution_id: int) -> int:
    execution = ResearchExecution.objects.select_related("project").get(id=execution_id)
    build_swot_analysis(execution.project, execution)
    return execution_id
