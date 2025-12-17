from django.contrib.auth import logout
from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import RegisterSerializers, LoginSerializer
from rest_framework.authtoken.models import Token
from .models import User
class RegisterView(APIView):
    def post(self, request):
        serializers = RegisterSerializers(data=request.data)
        if serializers.is_valid():
            user = serializers.save()
            token,created =Token.objects.get_or_create(user=user)
            return Response({"token":token.key},status=status.HTTP_201_CREATED)
        return Response(serializers.errors,status=status.HTTP_400_BAD_REQUEST)
class LoginView(APIView):
    def post(self, request):
        serializers = LoginSerializer(data=request.data)
        if serializers.is_valid():
            user = serializers.validated_data['user']
            token,created =Token.objects.get_or_create(user=user)
            return Response({"token":token.key},status=status.HTTP_201_CREATED)
        return Response(serializers.errors,status=status.HTTP_400_BAD_REQUEST)
class LogoutView(APIView):
    def post(self, request):
        request.user.auth_token.delete()
        logout(request)
        return Response({"massage":"Logout out"},status=status.HTTP_200_OK)