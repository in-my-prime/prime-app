from rest_framework import serializers

from .models import Contribution, GroupExpense, RotationalPayout, WelfareFundEntry


class ContributionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contribution
        fields = "__all__"


class WelfareFundEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = WelfareFundEntry
        fields = "__all__"


class GroupExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = GroupExpense
        fields = "__all__"


class RotationalPayoutSerializer(serializers.ModelSerializer):
    class Meta:
        model = RotationalPayout
        fields = "__all__"
