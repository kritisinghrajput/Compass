from collections.abc import Iterable
from decimal import Decimal
from typing import Any

from apps.ai.client import BaseResearchAIClient, get_ai_client
from apps.ai.prompts import competitor_prompt, swot_prompt, trend_prompt
from apps.analysis.models import Competitor, MarketTrend, SWOTAnalysis
from apps.research.models import ResearchExecution, ResearchProject


def _normalize_items(payload: Any, key: str) -> list[dict]:
    if isinstance(payload, dict) and key in payload and isinstance(payload[key], list):
        return [item for item in payload[key] if isinstance(item, dict)]
    if isinstance(payload, list):
        return [item for item in payload if isinstance(item, dict)]
    return []


def _score(index: int) -> int:
    return max(100 - index * 10, 10)


def build_competitor_research(project: ResearchProject, execution: ResearchExecution, ai_client: BaseResearchAIClient | None = None) -> list[Competitor]:
    ai_client = ai_client or get_ai_client()
    response = ai_client.generate_json(competitor_prompt(project))
    Competitor.objects.filter(execution=execution).delete()

    competitors: list[Competitor] = []
    direct_items = _normalize_items(response.payload, "direct_competitors")
    indirect_items = _normalize_items(response.payload, "indirect_competitors")

    for index, item in enumerate(direct_items):
        competitors.append(
            Competitor.objects.create(
                project=project,
                execution=execution,
                competitor_type=Competitor.CompetitorType.DIRECT,
                name=item.get("name", "Unknown Competitor"),
                website=item.get("website", ""),
                description=item.get("description", ""),
                pricing_model=item.get("pricing_model", ""),
                target_audience=item.get("target_audience", ""),
                source_url=item.get("source_url", ""),
                relevance_score=item.get("relevance_score", _score(index)),
            )
        )

    for index, item in enumerate(indirect_items):
        competitors.append(
            Competitor.objects.create(
                project=project,
                execution=execution,
                competitor_type=Competitor.CompetitorType.INDIRECT,
                name=item.get("name", "Unknown Adjacent Competitor"),
                website=item.get("website", ""),
                description=item.get("description", ""),
                pricing_model=item.get("pricing_model", ""),
                target_audience=item.get("target_audience", ""),
                source_url=item.get("source_url", ""),
                relevance_score=item.get("relevance_score", _score(index)),
            )
        )

    return competitors


def build_market_trends(project: ResearchProject, execution: ResearchExecution, ai_client: BaseResearchAIClient | None = None) -> list[MarketTrend]:
    ai_client = ai_client or get_ai_client()
    response = ai_client.generate_json(trend_prompt(project))
    MarketTrend.objects.filter(execution=execution).delete()

    trends: list[MarketTrend] = []
    for index, item in enumerate(_normalize_items(response.payload, "trends")):
        trends.append(
            MarketTrend.objects.create(
                project=project,
                execution=execution,
                title=item.get("title", "Untitled Trend"),
                summary=item.get("summary", ""),
                opportunity=item.get("opportunity", ""),
                risk=item.get("risk", ""),
                category=item.get("category", ""),
                source_url=item.get("source_url", ""),
                confidence_score=Decimal(str(item.get("confidence_score", max(0.95 - index * 0.1, 0.25)))),
            )
        )
    return trends


def build_swot_analysis(project: ResearchProject, execution: ResearchExecution, ai_client: BaseResearchAIClient | None = None) -> SWOTAnalysis:
    ai_client = ai_client or get_ai_client()
    response = ai_client.generate_json(swot_prompt(project))
    SWOTAnalysis.objects.filter(execution=execution).delete()
    return SWOTAnalysis.objects.create(
        project=project,
        execution=execution,
        strengths=list(response.payload.get("strengths", [])),
        weaknesses=list(response.payload.get("weaknesses", [])),
        opportunities=list(response.payload.get("opportunities", [])),
        threats=list(response.payload.get("threats", [])),
        summary=response.payload.get("summary", ""),
    )
