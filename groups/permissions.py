from rest_framework.permissions import BasePermission, SAFE_METHODS

from .models import Membership


class GroupRolePermission(BasePermission):
    """
    Reusable RBAC permission for group-scoped APIs.
    Expected view attributes:
    - object_group_path (default: "group")
    - group_data_field (default: "group")
    - write_roles (default: ADMIN,TREASURER)
    - read_roles (default: ADMIN,TREASURER,MEMBER)
    - create_roles (optional)
    - allow_create_without_group (default: False)
    - group_create_resolver (optional callable)
    """

    default_write_roles = {Membership.Role.ADMIN, Membership.Role.TREASURER}
    default_read_roles = {Membership.Role.ADMIN, Membership.Role.TREASURER, Membership.Role.MEMBER}

    def _resolve_path(self, obj, path):
        if path in (None, "", "self"):
            return getattr(obj, "id", None)
        current = obj
        for part in path.split("."):
            current = getattr(current, part, None)
            if current is None:
                return None
        return getattr(current, "id", current)

    def _membership_role(self, user, group_id):
        if not group_id or not user.is_authenticated:
            return None
        membership = Membership.objects.filter(group_id=group_id, user=user, is_active=True).first()
        return membership.role if membership else None

    def _has_any_membership(self, user):
        return Membership.objects.filter(user=user, is_active=True).exists()

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        if request.user.is_superuser:
            return True

        action = getattr(view, "action", "").lower()
        write_roles = set(getattr(view, "write_roles", self.default_write_roles))
        read_roles = set(getattr(view, "read_roles", self.default_read_roles))
        create_roles = set(getattr(view, "create_roles", write_roles))

        if action == "create":
            if getattr(view, "allow_create_without_group", False):
                return True
            field = getattr(view, "group_data_field", "group")
            raw_value = request.data.get(field) or request.query_params.get(field) or request.data.get("group")
            resolver = getattr(view, "group_create_resolver", None)
            group_id = resolver(raw_value) if callable(resolver) else raw_value
            role = self._membership_role(request.user, group_id)
            return role in create_roles

        if request.method in SAFE_METHODS:
            group_filter_field = getattr(view, "group_data_field", "group")
            group_id = request.query_params.get(group_filter_field)
            if group_id:
                role = self._membership_role(request.user, group_id)
                return role in read_roles
            return self._has_any_membership(request.user)

        # Non-object custom actions still need membership.
        group_filter_field = getattr(view, "group_data_field", "group")
        group_id = request.data.get(group_filter_field) or request.query_params.get(group_filter_field) or request.data.get("group")
        resolver = getattr(view, "group_create_resolver", None)
        if callable(resolver):
            group_id = resolver(group_id)
        if not group_id:
            if getattr(view, "kwargs", {}).get("pk"):
                return self._has_any_membership(request.user)
            return False
        role = self._membership_role(request.user, group_id)
        return role in write_roles

    def has_object_permission(self, request, view, obj):
        if request.user.is_superuser:
            return True
        write_roles = set(getattr(view, "write_roles", self.default_write_roles))
        read_roles = set(getattr(view, "read_roles", self.default_read_roles))
        path = getattr(view, "object_group_path", "group")
        group_id = self._resolve_path(obj, path)
        role = self._membership_role(request.user, group_id)
        if request.method in SAFE_METHODS:
            return role in read_roles
        return role in write_roles
