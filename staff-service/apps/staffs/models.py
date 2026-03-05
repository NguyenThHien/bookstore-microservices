from django.db import models


class Staff(models.Model):
    ROLE_CHOICES = [
        ("STAFF", "Staff"),
        ("ADMIN_STAFF", "Admin Staff"),
    ]

    email = models.EmailField(unique=True)
    password_hash = models.CharField(max_length=255)
    name = models.CharField(max_length=200, blank=True, default="")
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="STAFF")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)