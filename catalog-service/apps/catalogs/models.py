from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=200)
    parent_id = models.BigIntegerField(null=True, blank=True)  

    def __str__(self):
        return self.name


class BookCategory(models.Model):
    book_id = models.BigIntegerField(db_index=True)  # ref book-service
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    class Meta:
        unique_together = ("book_id", "category")