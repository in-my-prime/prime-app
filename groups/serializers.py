from rest_framework import serializers

from .models import ChamaGroup, GroupInvite, Membership


class MembershipSerializer(serializers.ModelSerializer):
    user_username = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = Membership
        fields = ["id", "group", "user", "user_username", "role", "is_active", "joined_on"]


class GroupSerializer(serializers.ModelSerializer):
    memberships = MembershipSerializer(many=True, read_only=True)

    class Meta:
        model = ChamaGroup
        fields = ["id", "name", "description", "county", "meeting_day", "created_by", "memberships", "created_at"]
        read_only_fields = ["created_by"]


class GroupInviteSerializer(serializers.ModelSerializer):
    class Meta:
        model = GroupInvite
        fields = ["id", "group", "email", "invited_by", "accepted", "created_at"]
        read_only_fields = ["invited_by", "accepted"]
