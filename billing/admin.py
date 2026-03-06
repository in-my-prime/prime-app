from django.contrib import admin

from .models import GroupSubscription, Invoice, SubscriptionPlan

admin.site.register(SubscriptionPlan)
admin.site.register(GroupSubscription)
admin.site.register(Invoice)
