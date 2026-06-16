from rest_framework import serializers

from apps.analysis.serializers import CompetitorSerializer, MarketTrendSerializer, SWOTAnalysisSerializer
from apps.research.models import ResearchExecution, ResearchProject
from apps.reports.serializers import ExecutiveReportSerializer


class ResearchExecutionSerializer(serializers.ModelSerializer):
    competitors = CompetitorSerializer(many=True, read_only=True)
    market_trends = MarketTrendSerializer(many=True, read_only=True)
    swot_analysis = SWOTAnalysisSerializer(read_only=True)
    executive_report = ExecutiveReportSerializer(read_only=True)

    class Meta:
        model = ResearchExecution
        fields = (
            "id",
            "project",
            "status",
            "input_snapshot",
            "ai_provider",
            "ai_model",
            "summary",
            "error_message",
            "started_at",
            "completed_at",
            "competitors",
            "market_trends",
            "swot_analysis",
            "executive_report",
            "created_at",
            "updated_at",
        )
        read_only_fields = fields


class ResearchProjectSerializer(serializers.ModelSerializer):
    executions = ResearchExecutionSerializer(many=True, read_only=True)
    execution_count = serializers.SerializerMethodField()
    latest_status = serializers.SerializerMethodField()

    def get_execution_count(self, obj):
        return obj.executions.count()

    def get_latest_status(self, obj):
        latest_execution = obj.executions.order_by("-created_at").first()
        return latest_execution.status if latest_execution else None

    class Meta:
        model = ResearchProject
        fields = (
            "id",
            "user",
            "name",
            "website",
            "idea_description",
            "industry",
            "status",
            "metadata",
            "execution_count",
            "latest_status",
            "executions",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "user", "status", "execution_count", "latest_status", "executions", "created_at", "updated_at")
