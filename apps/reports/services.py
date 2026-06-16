from apps.ai.client import BaseResearchAIClient, get_ai_client
from apps.ai.prompts import report_prompt
from apps.analysis.models import Competitor, MarketTrend, SWOTAnalysis
from apps.reports.models import ExecutiveReport
from apps.research.models import ResearchExecution, ResearchProject


def build_executive_report(project: ResearchProject, execution: ResearchExecution, ai_client: BaseResearchAIClient | None = None) -> ExecutiveReport:
    ai_client = ai_client or get_ai_client()
    response = ai_client.generate_json(report_prompt(project))

    competitors = Competitor.objects.filter(execution=execution)
    trends = MarketTrend.objects.filter(execution=execution)
    swot = SWOTAnalysis.objects.get(execution=execution)

    markdown = (
        f"# {project.name} Research Report\n\n"
        f"## Market Overview\n{response.payload.get('market_overview', '')}\n\n"
        f"## Competitor Analysis\n{response.payload.get('competitor_analysis', '')}\n\n"
        f"## SWOT Summary\n{response.payload.get('swot_summary', swot.summary)}\n\n"
        f"## Recommendations\n{response.payload.get('recommendations', '')}\n\n"
        f"## Risk Assessment\n{response.payload.get('risk_assessment', '')}\n"
    )

    report, _ = ExecutiveReport.objects.update_or_create(
        execution=execution,
        defaults={
            "project": project,
            "title": f"{project.name} Executive Research Report",
            "market_overview": response.payload.get("market_overview", ""),
            "competitor_analysis": response.payload.get("competitor_analysis", ""),
            "swot_summary": response.payload.get("swot_summary", swot.summary),
            "recommendations": response.payload.get("recommendations", ""),
            "risk_assessment": response.payload.get("risk_assessment", ""),
            "report_markdown": markdown,
            "report_payload": {
                **response.payload,
                "competitor_count": competitors.count(),
                "trend_count": trends.count(),
                "strengths": swot.strengths,
                "weaknesses": swot.weaknesses,
                "opportunities": swot.opportunities,
                "threats": swot.threats,
            },
        },
    )
    return report
