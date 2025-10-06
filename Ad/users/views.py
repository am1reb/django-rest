from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth.models import User
from .serializers import UserRegisterSerializer, UserLoginSerializer, UserProfileSerializer, UserUpdateProfileSerializer
from rest_framework import status, permissions
from django.contrib.auth import login


class UserRegisterView(APIView):
    def post(self, request):
        ser_data = UserRegisterSerializer(data=request.data)
        if ser_data.is_valid():
            User.objects.create_user(
                username=ser_data.validated_data['username'],
                email=ser_data.validated_data['email'],
                password=ser_data.validated_data['password'],
            )
            return Response({
                "username": ser_data.validated_data['username'],
                "email": ser_data.validated_data['email'],
                "message": "User registered successfully"
            }, status=status.HTTP_201_CREATED)
        return Response(ser_data.errors, status=status.HTTP_400_BAD_REQUEST)

class UserLoginView(APIView):
    permission_classes = (permissions.AllowAny,)

    def post(self, request):
        ser_data = UserLoginSerializer(data=request.data)
        ser_data.is_valid(raise_exception=True)
        user = ser_data.validated_data['user']
        login(request, user)
        return Response({
            "messages": "Login successfully",
            "username": user.username,
            "email": user.email,
        }, status=status.HTTP_200_OK)

class UserProfileView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def get(self, request):
        ser_data = UserProfileSerializer(request.user)
        return Response(ser_data.data, status=status.HTTP_200_OK)

class UserUpdateProfileView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def patch(self, request):
        ser_data = UserUpdateProfileSerializer(request.user, data=request.data, partial=True)
        if ser_data.is_valid():
            ser_data.save()
            return Response(ser_data.data, status=status.HTTP_200_OK)
        return Response(ser_data.errors, status=status.HTTP_400_BAD_REQUEST)

