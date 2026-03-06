from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import AnnouncementViewSet, AttendanceViewSet, MeetingViewSet

router = DefaultRouter()
router.register("items", MeetingViewSet, basename="meeting")
router.register("attendance", AttendanceViewSet, basename="attendance")
router.register("announcements", AnnouncementViewSet, basename="announcement")

urlpatterns = [path("", include(router.urls))]
