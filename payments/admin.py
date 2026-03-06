from django.contrib import admin

from .models import MpesaCallbackLog, PaymentRequest, PaymentTransaction

admin.site.register(PaymentRequest)
admin.site.register(PaymentTransaction)
admin.site.register(MpesaCallbackLog)
