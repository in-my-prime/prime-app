from django.contrib import admin

from .models import Contribution, GroupExpense, RotationalPayout, WelfareFundEntry

admin.site.register(Contribution)
admin.site.register(WelfareFundEntry)
admin.site.register(GroupExpense)
admin.site.register(RotationalPayout)
