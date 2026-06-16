from django.contrib import admin

from apps.research.models import ResearchExecution, ResearchProject


@admin.register(ResearchProject)
class ResearchProjectAdmin(admin.ModelAdmin):
    list_display = ("name", "user", "industry", "status", "created_at")
    list_filter = ("status", "industry")
    search_fields = ("name", "website", "idea_description")


@admin.register(ResearchExecution)
class ResearchExecutionAdmin(admin.ModelAdmin):
    list_display = ("project", "status", "ai_provider", "ai_model", "created_at")
    list_filter = ("status", "ai_provider")
    search_fields = ("project__name",)
