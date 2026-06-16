from rest_framework import serializers

from apps.analysis.models import Competitor, MarketTrend, SWOTAnalysis


class CompetitorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Competitor
        fields = (
            "id",
            "project",
            "execution",
            "competitor_type",
            "name",
            "website",
            "description",
            "pricing_model",
            "target_audience",
            "source_url",
            "relevance_score",
            "created_at",
            "updated_at",
        )
        read_only_fields = fields


class MarketTrendSerializer(serializers.ModelSerializer):
    class Meta:
        model = MarketTrend
        fields = (
            "id",
            "project",
            "execution",
            "title",
            "summary",
            "opportunity",
            "risk",
            "category",
            "source_url",
            "confidence_score",
            "created_at",
            "updated_at",
        )
        read_only_fields = fields


class SWOTAnalysisSerializer(serializers.ModelSerializer):
    class Meta:
        model = SWOTAnalysis
        fields = (
            "id",
            "project",
            "execution",
            "strengths",
            "weaknesses",
            "opportunities",
            "threats",
            "summary",
            "created_at",
            "updated_at",
        )
        read_only_fields = fields
