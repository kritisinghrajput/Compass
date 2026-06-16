from django.contrib.auth import get_user_model
from django.contrib.auth.views import LoginView
from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from apps.accounts.serializers import RegisterSerializer, UserSerializer

User = get_user_model()


class RegisterAPIView(generics.CreateAPIView):
    permission_classes = [permissions.AllowAny]
    serializer_class = RegisterSerializer


class MeAPIView(APIView):
    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)


class LoginAPIView(TokenObtainPairView):
    permission_classes = [permissions.AllowAny]


class WebLoginView(LoginView):
    template_name = "accounts/login.html"


class RefreshAPIView(TokenRefreshView):
    permission_classes = [permissions.AllowAny]
