from django.db import models


class ShipMethod(models.Model):
    code = models.CharField(max_length=50, unique=True)  # GHN, GHTK...
    name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)

    base_fee = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    estimated_days = models.PositiveIntegerField(default=3)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.code} - {self.name}"


class Shipment(models.Model):
    STATUS_CHOICES = [
        ("CREATED", "Created"),
        ("PICKED", "Picked"),
        ("IN_TRANSIT", "In Transit"),
        ("DELIVERED", "Delivered"),
        ("CANCELLED", "Cancelled"),
    ]

    method = models.ForeignKey(ShipMethod, on_delete=models.PROTECT, related_name="shipments")

    fee = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="CREATED")
    tracking_code = models.CharField(max_length=100, blank=True, default="")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)