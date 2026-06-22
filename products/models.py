from django.db import models

# Create your models here.

class Product(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='image/products/')
    description = models.TextField(null=True, blank=True)
    price = models.IntegerField(null=True, blank=True)

    added_time = models.DateTimeField(auto_now_add=True)
    update_time = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
