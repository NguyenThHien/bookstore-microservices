from django.db import models

# Create your models here.
from django.db import models


class Recommendation(models.Model):
    customer_id = models.BigIntegerField(db_index=True)  # ref customer-service
    book_id = models.BigIntegerField(db_index=True)      # ref book-service

    score = models.FloatField(default=0)
    reason = models.CharField(max_length=255, blank=True, default="")

    generated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("customer_id", "book_id")