from django.db import models


class PaymentMethod(models.Model):
    code = models.CharField(max_length=50, unique=True)  # COD, MOMO, VNPAY...
    name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)

    fee_flat = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    fee_percent = models.DecimalField(max_digits=5, decimal_places=2, default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.code} - {self.name}"


class PaymentUse(models.Model):
    STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("SUCCESS", "Success"),
        ("FAILED", "Failed"),
        ("CANCELED", "Canceled"),
    ]

    method = models.ForeignKey(PaymentMethod, on_delete=models.PROTECT, related_name="payments")

    amount = models.DecimalField(max_digits=12, decimal_places=2)
    currency = models.CharField(max_length=10, default="VND")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="PENDING")

    transaction_ref = models.CharField(max_length=255, blank=True, default="")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)