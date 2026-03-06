from django.contrib import admin

from .models import Announcement, Attendance, Meeting

admin.site.register(Meeting)
admin.site.register(Attendance)
admin.site.register(Announcement)
