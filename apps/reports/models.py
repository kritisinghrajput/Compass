from django.db import models

from apps.common.models import TimeStampedModel
from apps.research.models import ResearchExecution, ResearchProject


class ExecutiveReport(TimeStampedModel):
    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        GENERATED = "generated", "Generated"
        PUBLISHED = "published", "Published"

    project = models.ForeignKey(ResearchProject, on_delete=models.CASCADE, related_name="executive_reports")
    execution = models.OneToOneField(ResearchExecution, on_delete=models.CASCADE, related_name="executive_report")
    title = models.CharField(max_length=255)
    market_overview = models.TextField()
    competitor_analysis = models.TextField()
    swot_summary = models.TextField()
    recommendations = models.TextField()
    risk_assessment = models.TextField()
    report_markdown = models.TextField(blank=True)
    report_payload = models.JSONField(default=dict, blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.GENERATED)
    published_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ("-created_at",)

    def __str__(self) -> str:
        return self.title
