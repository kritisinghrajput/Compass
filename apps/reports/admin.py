from django.contrib import admin

from apps.reports.models import ExecutiveReport


@admin.register(ExecutiveReport)
class ExecutiveReportAdmin(admin.ModelAdmin):
    list_display = ("title", "project", "status", "created_at")
    list_filter = ("status",)
    search_fields = ("title", "project__name")
