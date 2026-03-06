from django.contrib import admin

from .models import ChamaGroup, GroupInvite, Membership

admin.site.register(ChamaGroup)
admin.site.register(Membership)
admin.site.register(GroupInvite)
