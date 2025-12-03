from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Report
from drf_yasg import openapi

#serializer that validates and creates staff users/serializer который валидирует и создает сотрудников
class StaffRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ["username", "password"]

    def create(self, validated_data):
        return User.objects.create_user(
            username=validated_data["username"],
            password=validated_data["password"],
            is_staff=True,
            is_superuser=False,
        )
        

class ReportSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField()
    
    class Meta:
        model = Report
        fields = ['id', 'category', 'message', 'author', 'created_at']
    
    #Hide author field for staff users/Скрывать автора для сотрудников 
    def to_representation(self, instance):
        data = super().to_representation(instance)
        request = self.context.get('request', None)
        if request:
            user = request.user
            if not user.is_superuser:
                data.pop('author', None)  
        return data