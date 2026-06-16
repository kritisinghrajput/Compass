from django.urls import path

from apps.accounts.views import LoginAPIView, MeAPIView, RefreshAPIView, RegisterAPIView

urlpatterns = [
    path("register/", RegisterAPIView.as_view(), name="register"),
    path("login/", LoginAPIView.as_view(), name="login"),
    path("refresh/", RefreshAPIView.as_view(), name="token_refresh"),
    path("me/", MeAPIView.as_view(), name="me"),
]
