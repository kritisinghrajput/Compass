from django.urls import path

from apps.accounts.views import WebLoginView

urlpatterns = [
    path("login/", WebLoginView.as_view(), name="web-login"),
]