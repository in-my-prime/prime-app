from django.conf import settings
from django.db import models

from core.models import UUIDTimeStampedModel


class ChamaGroup(UUIDTimeStampedModel):
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    county = models.CharField(max_length=80, blank=True)
    meeting_day = models.CharField(max_length=20, blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="created_groups")

    def __str__(self):
        return self.name


class Membership(UUIDTimeStampedModel):
    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Admin"
        TREASURER = "TREASURER", "Treasurer"
        MEMBER = "MEMBER", "Member"

    group = models.ForeignKey(ChamaGroup, related_name="memberships", on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="memberships", on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.MEMBER)
    is_active = models.BooleanField(default=True)
    joined_on = models.DateField(auto_now_add=True)

    class Meta:
        unique_together = ("group", "user")

    def __str__(self):
        return f"{self.user} @ {self.group} ({self.role})"


class GroupInvite(UUIDTimeStampedModel):
    group = models.ForeignKey(ChamaGroup, related_name="invites", on_delete=models.CASCADE)
    email = models.EmailField()
    invited_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    accepted = models.BooleanField(default=False)
