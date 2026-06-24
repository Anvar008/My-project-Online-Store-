from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.

class CustomUser(AbstractUser):
    phone = models.CharField(max_length=221)


class Profile(AbstractUser):
    user = models.CharField(max_length=221)
    age = models.IntegerField(blank=True, null=True)
    avatar = models.ImageField(blank=True, null=True)
    bio = models.TextField(blank=True, null=True)

