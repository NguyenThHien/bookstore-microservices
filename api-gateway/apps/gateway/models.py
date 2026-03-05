from django.db import models


class RequestLog(models.Model):
    path = models.CharField(max_length=255)
    method = models.CharField(max_length=10)
    status_code = models.IntegerField(default=200)
    created_at = models.DateTimeField(auto_now_add=True)