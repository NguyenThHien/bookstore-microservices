from django.db import models


class Order(models.Model):
    STATUS_CHOICES = [
        ("CREATED", "Created"),
        ("PAYMENT_PENDING", "Payment Pending"),
        ("PAID", "Paid"),
        ("PAYMENT_FAILED", "Payment Failed"),
        ("SHIPPING", "Shipping"),
        ("DELIVERED", "Delivered"),
        ("CANCELLED", "Cancelled"),
        ("COMPLETED", "Completed"),
    ]

    customer_id = models.BigIntegerField(db_index=True)  # ref customer-service Customer.id
    cart_id = models.BigIntegerField(db_index=True)      # ref cart-service Cart.id (optional)

    pay_method_code = models.CharField(max_length=50)    # VD: COD, MOMO
    ship_method_code = models.CharField(max_length=50)   # VD: GHN, GHTK

    total_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="CREATED")
    receiver_name = models.CharField(max_length=200)
    receiver_phone = models.CharField(max_length=30)
    address_line = models.CharField(max_length=255)
    city = models.CharField(max_length=100, blank=True, default="")
    note = models.CharField(max_length=255, blank=True, default="")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    book_id = models.BigIntegerField(db_index=True)  # ref book-service Book.id

    title_snapshot = models.CharField(max_length=255, blank=True, default="")
    unit_price_snapshot = models.DecimalField(max_digits=12, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)