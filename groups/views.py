from rest_framework import permissions, viewsets

from .models import ChamaGroup, GroupInvite, Membership
from .permissions import GroupRolePermission
from .serializers import GroupInviteSerializer, GroupSerializer, MembershipSerializer


class GroupViewSet(viewsets.ModelViewSet):
    serializer_class = GroupSerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    queryset = ChamaGroup.objects.all()
    filterset_fields = ["county"]
    search_fields = ["name", "description"]
    allow_create_without_group = True
    write_roles = {Membership.Role.ADMIN}
    object_group_path = "self"
    group_data_field = "id"

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class MembershipViewSet(viewsets.ModelViewSet):
    serializer_class = MembershipSerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    queryset = Membership.objects.select_related("user", "group")
    filterset_fields = ["group", "role", "is_active"]
    write_roles = {Membership.Role.ADMIN}
    create_roles = {Membership.Role.ADMIN}
    object_group_path = "group"
    group_data_field = "group"


class GroupInviteViewSet(viewsets.ModelViewSet):
    serializer_class = GroupInviteSerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    queryset = GroupInvite.objects.select_related("group")
    write_roles = {Membership.Role.ADMIN}
    create_roles = {Membership.Role.ADMIN}
    object_group_path = "group"
    group_data_field = "group"

    def perform_create(self, serializer):
        serializer.save(invited_by=self.request.user)
