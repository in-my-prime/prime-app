from django.db import models

from core.models import UUIDTimeStampedModel
from groups.models import ChamaGroup, Membership


class Meeting(UUIDTimeStampedModel):
    group = models.ForeignKey(ChamaGroup, related_name="meetings", on_delete=models.CASCADE)
    title = models.CharField(max_length=120)
    agenda = models.TextField(blank=True)
    meeting_datetime = models.DateTimeField()
    location = models.CharField(max_length=120, blank=True)
    virtual_link = models.URLField(blank=True)


class Attendance(UUIDTimeStampedModel):
    meeting = models.ForeignKey(Meeting, related_name="attendance", on_delete=models.CASCADE)
    member = models.ForeignKey(Membership, related_name="attendance", on_delete=models.CASCADE)
    present = models.BooleanField(default=False)
    remarks = models.CharField(max_length=255, blank=True)

    class Meta:
        unique_together = ("meeting", "member")


class Announcement(UUIDTimeStampedModel):
    group = models.ForeignKey(ChamaGroup, related_name="announcements", on_delete=models.CASCADE)
    posted_by = models.ForeignKey(Membership, related_name="announcements", on_delete=models.PROTECT)
    title = models.CharField(max_length=120)
    body = models.TextField()
    is_pinned = models.BooleanField(default=False)
