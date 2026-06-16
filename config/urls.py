from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("apps.accounts.web_urls")),
    path("api/auth/", include("apps.accounts.urls")),
    path("api/research/", include("apps.research.urls")),
    path("api/analysis/", include("apps.analysis.urls")),
    path("api/reports/", include("apps.reports.urls")),
    path("", include("apps.dashboard.urls")),
]
