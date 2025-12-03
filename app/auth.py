from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from django.contrib.auth.models import User
from .serializers import StaffRegisterSerializer
from rest_framework.permissions import IsAdminUser, IsAuthenticated

class RegisterStaff(APIView):
    permission_classes = [IsAdminUser]
    @swagger_auto_schema(
        operation_description="Register a new staff user (Admin only)/Создать нового сотрудника (только для админа)",
        request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'username': openapi.Schema(type=openapi.TYPE_STRING, example="staffuser"),
            'password': openapi.Schema(type=openapi.TYPE_STRING, example="staffpassword"),
        },
    ),  
        responses={201: openapi.Response('Staff user registered successfully/Сотрудник успешно зарегистрирован'), 400: 'Bad Request'},
    )
    def post(self, request):
        #using serializer to handle user creation logic
        serializer = StaffRegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Staff user registered successfully/Сотрудник успешно зарегистрирован"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class UserInfo(APIView):
    permission_classes = [IsAuthenticated]
    
    @swagger_auto_schema(
        operation_description="Get information about the authenticated user/Получить информацию о пользователе",
        responses={200: openapi.Response('User info retrieved successfully/Информация о пользователе успешно получена'), 401: 'Unauthorized/Неавторизован'},
    )
    def get(self, request):
        user = request.user
        role = None
        if user.is_superuser:
            role = "admin"
        elif user.is_staff:
            role = "staff"
        else:
            role = "unknown"
        user_info = {
            "username": user.username,
            "role": role,
            "registered_at": user.date_joined,
        }
        return Response(user_info, status=status.HTTP_200_OK)