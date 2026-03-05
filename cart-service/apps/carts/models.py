from django.db import models


class Cart(models.Model):
    STATUS_CHOICES = [
        ("ACTIVE", "Active"),
        ("ORDERED", "Ordered"),
    ]

    customer_id = models.BigIntegerField(db_index=True)  # ref customer-service 
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="ACTIVE")
    created_at = models.DateTimeField(auto_now_add=True)


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name="items")
    book_id = models.BigIntegerField(db_index=True)  # ref book-service 

    quantity = models.PositiveIntegerField(default=1)

    # snapshot giá tại thời điểm add vào cart 
    unit_price_snapshot = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    class Meta:
        unique_together = ("cart", "book_id")