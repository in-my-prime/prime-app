from django.contrib.auth.models import AbstractUser
from django.db import models

from core.fields import EncryptedTextField
from core.models import UUIDTimeStampedModel


class User(AbstractUser):
    phone_number = models.CharField(max_length=20, unique=True)
    national_id = EncryptedTextField(blank=True)
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return self.username


class UserProfile(UUIDTimeStampedModel):
    user = models.OneToOneField(User, related_name="profile", on_delete=models.CASCADE)
    avatar_url = models.URLField(blank=True)
    bio = models.TextField(blank=True)
    employment_status = models.CharField(max_length=50, blank=True)
    monthly_income = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} profile"
