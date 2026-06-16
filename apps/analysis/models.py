from django.db import models

from apps.common.models import TimeStampedModel
from apps.research.models import ResearchExecution, ResearchProject


class Competitor(TimeStampedModel):
    class CompetitorType(models.TextChoices):
        DIRECT = "direct", "Direct"
        INDIRECT = "indirect", "Indirect"

    project = models.ForeignKey(ResearchProject, on_delete=models.CASCADE, related_name="competitors")
    execution = models.ForeignKey(ResearchExecution, on_delete=models.CASCADE, related_name="competitors")
    competitor_type = models.CharField(max_length=20, choices=CompetitorType.choices)
    name = models.CharField(max_length=255)
    website = models.URLField(blank=True)
    description = models.TextField(blank=True)
    pricing_model = models.CharField(max_length=255, blank=True)
    target_audience = models.CharField(max_length=255, blank=True)
    source_url = models.URLField(blank=True)
    relevance_score = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ("-relevance_score", "name")

    def __str__(self) -> str:
        return self.name


class MarketTrend(TimeStampedModel):
    project = models.ForeignKey(ResearchProject, on_delete=models.CASCADE, related_name="market_trends")
    execution = models.ForeignKey(ResearchExecution, on_delete=models.CASCADE, related_name="market_trends")
    title = models.CharField(max_length=255)
    summary = models.TextField()
    opportunity = models.TextField(blank=True)
    risk = models.TextField(blank=True)
    category = models.CharField(max_length=150, blank=True)
    source_url = models.URLField(blank=True)
    confidence_score = models.DecimalField(max_digits=4, decimal_places=2, default=0)

    class Meta:
        ordering = ("-confidence_score", "title")

    def __str__(self) -> str:
        return self.title


class SWOTAnalysis(TimeStampedModel):
    project = models.ForeignKey(ResearchProject, on_delete=models.CASCADE, related_name="swot_analyses")
    execution = models.OneToOneField(ResearchExecution, on_delete=models.CASCADE, related_name="swot_analysis")
    strengths = models.JSONField(default=list, blank=True)
    weaknesses = models.JSONField(default=list, blank=True)
    opportunities = models.JSONField(default=list, blank=True)
    threats = models.JSONField(default=list, blank=True)
    summary = models.TextField(blank=True)

    def __str__(self) -> str:
        return f"SWOT for {self.project.name}"
