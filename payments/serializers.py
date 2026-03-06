from rest_framework import serializers

from .models import MpesaCallbackLog, PaymentRequest, PaymentTransaction


class PaymentRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = PaymentRequest
        fields = "__all__"
        read_only_fields = ["status", "checkout_request_id", "response_payload"]


class PaymentTransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = PaymentTransaction
        fields = "__all__"


class MpesaCallbackLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = MpesaCallbackLog
        fields = "__all__"
