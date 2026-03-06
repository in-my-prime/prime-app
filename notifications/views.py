from rest_framework import permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from groups.models import Membership
from groups.permissions import GroupRolePermission

from .models import Notification, NotificationPreference
from .serializers import NotificationPreferenceSerializer, NotificationSerializer
from .tasks import send_notification


class NotificationPreferenceViewSet(viewsets.ModelViewSet):
    queryset = NotificationPreference.objects.select_related("user")
    serializer_class = NotificationPreferenceSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ["user", "sms_enabled", "email_enabled", "push_enabled"]

    def get_queryset(self):
        if self.request.user.is_superuser:
            return self.queryset
        return self.queryset.filter(user=self.request.user)


class NotificationViewSet(viewsets.ModelViewSet):
    queryset = Notification.objects.select_related("recipient", "group")
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    filterset_fields = ["recipient", "group", "channel", "sent"]
    write_roles = {Membership.Role.ADMIN, Membership.Role.TREASURER}
    object_group_path = "group"

    def get_queryset(self):
        if self.request.user.is_superuser:
            return self.queryset
        return self.queryset.filter(recipient=self.request.user)

    @action(detail=True, methods=["post"], url_path="dispatch")
    def dispatch(self, request, pk=None):
        notification = self.get_object()
        send_notification.delay(str(notification.id))
        return Response({"detail": "Notification queued."})
