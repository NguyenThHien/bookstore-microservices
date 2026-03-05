from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=200)
    bio = models.TextField(blank=True, default="")

    def __str__(self):
        return self.name


class Publisher(models.Model):
    name = models.CharField(max_length=200, unique=True)
    website = models.CharField(max_length=255, blank=True, default="")

    def __str__(self):
        return self.name


class Book(models.Model):
    sku = models.CharField(max_length=50, unique=True)
    title = models.CharField(max_length=255)

    publisher = models.ForeignKey(Publisher, on_delete=models.PROTECT)
    authors = models.ManyToManyField(Author, related_name="books")

    price = models.DecimalField(max_digits=12, decimal_places=2)
    stock = models.IntegerField(default=0)

    description = models.TextField(blank=True, default="")
    cover_url = models.CharField(max_length=500, blank=True, default="")
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title