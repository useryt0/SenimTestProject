from django.db import models
from django.contrib.auth.models import User


class Report(models.Model):
    category = models.CharField(max_length=255)
    message = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

