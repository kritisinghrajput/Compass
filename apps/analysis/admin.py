from django.contrib import admin

from apps.analysis.models import Competitor, MarketTrend, SWOTAnalysis


@admin.register(Competitor)
class CompetitorAdmin(admin.ModelAdmin):
    list_display = ("name", "project", "competitor_type", "relevance_score")
    list_filter = ("competitor_type",)
    search_fields = ("name", "website", "target_audience")


@admin.register(MarketTrend)
class MarketTrendAdmin(admin.ModelAdmin):
    list_display = ("title", "project", "confidence_score", "category")
    list_filter = ("category",)
    search_fields = ("title", "summary")


@admin.register(SWOTAnalysis)
class SWOTAnalysisAdmin(admin.ModelAdmin):
    list_display = ("project", "created_at")
