from celery import shared_task

from apps.analysis.models import SWOTAnalysis
from apps.research.models import ResearchExecution
from apps.reports.services import build_executive_report


@shared_task
def generate_executive_report_task(execution_id: int) -> int:
    execution = ResearchExecution.objects.select_related("project").get(id=execution_id)
    swot_analysis = SWOTAnalysis.objects.filter(execution=execution).first()
    swot = (
        {
            "strengths": swot_analysis.strengths,
            "weaknesses": swot_analysis.weaknesses,
            "opportunities": swot_analysis.opportunities,
            "threats": swot_analysis.threats,
            "summary": swot_analysis.summary,
        }
        if swot_analysis
        else {}
    )
    build_executive_report(execution.project, execution, swot=swot)
    return execution_id
