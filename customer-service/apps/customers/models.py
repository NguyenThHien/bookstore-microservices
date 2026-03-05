from django.db import models


class Customer(models.Model):
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=200)
    password_hash = models.CharField(max_length=255)  
    phone = models.CharField(max_length=30, blank=True, default="")
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email


class CustomerAddress(models.Model):
    customer_id = models.BigIntegerField(db_index=True)  # ref Customer.id
    receiver_name = models.CharField(max_length=200)
    receiver_phone = models.CharField(max_length=30)
    address_line = models.CharField(max_length=255)
    city = models.CharField(max_length=100, blank=True, default="")
    note = models.CharField(max_length=255, blank=True, default="")
    is_default = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)