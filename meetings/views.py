from rest_framework import permissions, viewsets

from groups.models import Membership
from groups.permissions import GroupRolePermission

from .models import Announcement, Attendance, Meeting
from .serializers import AnnouncementSerializer, AttendanceSerializer, MeetingSerializer


def resolve_meeting_group_id(meeting_id):
    if not meeting_id:
        return None
    return Meeting.objects.filter(id=meeting_id).values_list("group_id", flat=True).first()


class MeetingViewSet(viewsets.ModelViewSet):
    queryset = Meeting.objects.select_related("group")
    serializer_class = MeetingSerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    filterset_fields = ["group", "meeting_datetime"]
    write_roles = {Membership.Role.ADMIN, Membership.Role.TREASURER}
    object_group_path = "group"


class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.select_related("meeting", "member")
    serializer_class = AttendanceSerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    filterset_fields = ["meeting", "member", "present"]
    group_data_field = "meeting"
    group_create_resolver = staticmethod(resolve_meeting_group_id)
    object_group_path = "meeting.group"
    write_roles = {Membership.Role.ADMIN, Membership.Role.TREASURER}


class AnnouncementViewSet(viewsets.ModelViewSet):
    queryset = Announcement.objects.select_related("group", "posted_by")
    serializer_class = AnnouncementSerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    filterset_fields = ["group", "is_pinned"]
    write_roles = {Membership.Role.ADMIN, Membership.Role.TREASURER}
    object_group_path = "group"
