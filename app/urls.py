from django.urls import path
from django.urls import re_path
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

from .reports import ReportsView
from .auth import RegisterStaff, UserInfo
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

schema_view = get_schema_view(
    openapi.Info(
        title="API Documentation",
        default_version='v1',
        description="Description of your API",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="contact@example.com"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=[permissions.AllowAny]
)

urlpatterns = [
    re_path(r'^docs/$', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    re_path(r'^playground/$', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path("auth/register", RegisterStaff.as_view(),name="register-staff-user"),
    # I decided to use standard JWT login view/Я решил использовать стандартный JWT login view
    path('auth/login', TokenObtainPairView.as_view(), name='token-obtain-pair'), 
    path('auth/refresh', TokenRefreshView.as_view(), name='token-refresh'),
    path('auth/me', UserInfo.as_view(), name='user-info'),
    path('reports', ReportsView.as_view(), name='reports'),
]