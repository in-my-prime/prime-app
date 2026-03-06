from datetime import date, datetime, timedelta
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.utils.timezone import make_aware

from analytics.models import ContributionTrendPrediction
from billing.models import GroupSubscription, SubscriptionPlan
from contributions.models import Contribution
from groups.models import ChamaGroup, Membership
from loans.models import Loan, LoanRepayment
from meetings.models import Meeting
from payments.models import PaymentTransaction

from ...models import User


class Command(BaseCommand):
    help = "Seed demo data for local development."

    def handle(self, *args, **options):
        admin, _ = User.objects.get_or_create(
            username="admin",
            defaults={"email": "admin@digitalchama.com", "phone_number": "+254700000001", "is_staff": True, "is_superuser": True},
        )
        admin.set_password("Admin123!")
        admin.save()

        treasurer, _ = User.objects.get_or_create(
            username="treasurer",
            defaults={"email": "treasurer@digitalchama.com", "phone_number": "+254700000002"},
        )
        treasurer.set_password("Admin123!")
        treasurer.save()

        member, _ = User.objects.get_or_create(
            username="member",
            defaults={"email": "member@digitalchama.com", "phone_number": "+254700000003"},
        )
        member.set_password("Admin123!")
        member.save()

        group, _ = ChamaGroup.objects.get_or_create(name="Nairobi Growth Chama", defaults={"created_by": admin, "county": "Nairobi"})
        admin_mem, _ = Membership.objects.get_or_create(group=group, user=admin, defaults={"role": Membership.Role.ADMIN})
        treas_mem, _ = Membership.objects.get_or_create(group=group, user=treasurer, defaults={"role": Membership.Role.TREASURER})
        member_mem, _ = Membership.objects.get_or_create(group=group, user=member, defaults={"role": Membership.Role.MEMBER})

        for m in [admin_mem, treas_mem, member_mem]:
            for i in range(1, 4):
                Contribution.objects.get_or_create(
                    group=group,
                    member=m,
                    contribution_month=date.today().replace(day=1) - timedelta(days=30 * i),
                    defaults={"amount": Decimal("5000.00"), "source": "MPESA"},
                )

        loan, _ = Loan.objects.get_or_create(
            group=group,
            borrower=member_mem,
            defaults={
                "approved_by": treas_mem,
                "principal": Decimal("20000.00"),
                "interest_rate": Decimal("10.00"),
                "term_months": 4,
                "status": Loan.Status.APPROVED,
            },
        )
        LoanRepayment.objects.get_or_create(loan=loan, paid_on=date.today() - timedelta(days=30), defaults={"amount": Decimal("5500.00")})

        PaymentTransaction.objects.get_or_create(
            group=group,
            member=member_mem,
            external_reference="DEMO-MPESA-001",
            defaults={
                "amount": Decimal("5000.00"),
                "transaction_date": make_aware(datetime.utcnow()),
                "status": PaymentTransaction.Status.SUCCESS,
                "reconciled": True,
            },
        )

        SubscriptionPlan.objects.get_or_create(name="Free Plan", tier=SubscriptionPlan.Tier.FREE, defaults={"max_members": 20})
        basic, _ = SubscriptionPlan.objects.get_or_create(
            name="Basic Plan", tier=SubscriptionPlan.Tier.BASIC, defaults={"monthly_price": 2500, "annual_price": 25000, "max_members": 100}
        )
        SubscriptionPlan.objects.get_or_create(
            name="Premium Plan",
            tier=SubscriptionPlan.Tier.PREMIUM,
            defaults={"monthly_price": 5000, "annual_price": 50000, "max_members": 500, "ai_insights_enabled": True, "priority_support": True},
        )
        GroupSubscription.objects.get_or_create(
            group=group,
            defaults={"plan": basic, "status": GroupSubscription.Status.ACTIVE, "started_on": date.today(), "renews_on": date.today() + timedelta(days=30)},
        )

        Meeting.objects.get_or_create(
            group=group,
            title="Monthly Planning Meeting",
            defaults={"meeting_datetime": make_aware(datetime.utcnow() + timedelta(days=7)), "location": "Westlands, Nairobi"},
        )

        ContributionTrendPrediction.objects.get_or_create(
            group=group, member=member_mem, horizon_months=3, defaults={"predicted_amount": Decimal("5400.00"), "confidence": Decimal("0.72")}
        )

        self.stdout.write(self.style.SUCCESS("Demo data seeded. Login: admin / Admin123!"))
