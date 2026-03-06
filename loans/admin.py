from django.contrib import admin

from .models import Loan, LoanRepayment

admin.site.register(Loan)
admin.site.register(LoanRepayment)
