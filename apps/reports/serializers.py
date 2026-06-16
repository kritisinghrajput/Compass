from rest_framework import serializers

from apps.reports.models import ExecutiveReport


class ExecutiveReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExecutiveReport
        fields = (
            "id",
            "project",
            "execution",
            "title",
            "market_overview",
            "competitor_analysis",
            "swot_summary",
            "recommendations",
            "risk_assessment",
            "report_markdown",
            "report_payload",
            "status",
            "published_at",
            "created_at",
            "updated_at",
        )
        read_only_fields = fields
