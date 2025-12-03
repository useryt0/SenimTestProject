from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework.permissions import IsAuthenticated
from .models import Report
from .serializers import ReportSerializer

class ReportsView(APIView):
    permission_classes = [IsAuthenticated]
    
    @swagger_auto_schema(
        operation_description="Get reports for the authenticated user/Получить отчеты для аутентифицированного пользователя",
        responses={200: openapi.Response('Reports retrieved successfully/Отчеты успешно получены'), 401: 'Unauthorized/Неавторизован' },
    )
    def get(self, request):
        user = request.user
        role = None
        #check user role/проверяем роль пользователя
        if user.is_superuser:
            reports = Report.objects.all() 
        elif user.is_staff:
            reports = Report.objects.filter(author=user)
        else:
            reports = Report.objects.none()
        
        serializer = ReportSerializer(reports, many=True, context ={'request': request})
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @swagger_auto_schema(
        operation_description="Create a report/Создать отчет",
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            properties={
                'category': openapi.Schema(type=openapi.TYPE_STRING, example="Продажи"),
                'message': openapi.Schema(type=openapi.TYPE_STRING, example="Месячный отчет по продажам"),
            },
        ),
        responses={200: openapi.Response('Report created successfully/Отчет успешно создан'), 401: 'Unauthorized/Неавторизован' },
    )
    def post(self, request):
        data = request.data.copy()
        serializer = ReportSerializer(data=data, context ={'request': request})
        if serializer.is_valid():
            serializer.save(author=request.user)
            return Response({"message": "Report created successfully/Отчет успешно создан"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)