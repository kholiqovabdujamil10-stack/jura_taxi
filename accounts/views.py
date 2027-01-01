from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import *
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.serializers import TokenRefreshSerializer
from rest_framework.permissions import IsAuthenticated

# Create your views here.


class RegisterAPIView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Register is successful'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




class LoginAPIView(APIView):
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        if not username or not password:
            return Response({'error': 'Fill in all fields'}, status=status.HTTP_400_BAD_REQUEST)

        user = authenticate(request, username=username, password=password)
        if user:
            refresh = RefreshToken.for_user(user)
            return Response({'access' :str(refresh.access_token) , 'refresh':str(refresh)})
        
        return Response({'error': 'Wrong username or password'}, status=status.HTTP_400_BAD_REQUEST)




class RefreshTokenAPIView(APIView):
    def post(self, request):
        serializer = TokenRefreshSerializer(data=request.data)
        if serializer.is_valid():
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




class LogoutAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        token = request.data.get('refresh')
        if not token:
            return Response({'error': 'Enter refresh token'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            refresh = RefreshToken(token)
            refresh.blacklist()
            return Response({'message': 'Logout is successful'}, status=status.HTTP_200_OK)
        except:
            return Response({'error': 'Invalid token'}, status=status.HTTP_400_BAD_REQUEST)