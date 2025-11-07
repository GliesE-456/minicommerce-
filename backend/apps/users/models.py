from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    # Extend later: phone, role, company etc
    is_vendor = models.BooleanField(default=False)