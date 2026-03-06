from statistics import mean

from django.db.models import Sum

from contributions.models import Contribution
from loans.models import Loan, LoanRepayment

from .models import CreditScoreSnapshot, RiskAlert

try:
    from sklearn.linear_model import LinearRegression
except Exception:  # pragma: no cover
    LinearRegression = None


def predict_member_contribution(member, horizon_months=3):
    rows = Contribution.objects.filter(member=member).order_by("contribution_month").values_list("amount", flat=True)
    values = [float(v) for v in rows]
    if not values:
        return 0.0, 0.0
    if len(values) < 2 or LinearRegression is None:
        return mean(values), 0.45
    X = [[idx] for idx in range(len(values))]
    y = values
    model = LinearRegression()
    model.fit(X, y)
    next_x = [[len(values) + horizon_months - 1]]
    return float(model.predict(next_x)[0]), 0.72


def generate_credit_score(member):
    loans = Loan.objects.filter(borrower=member)
    total_principal = float(loans.aggregate(total=Sum("principal"))["total"] or 0)
    repaid = float(LoanRepayment.objects.filter(loan__borrower=member).aggregate(total=Sum("amount"))["total"] or 0)
    ratio = 1.0 if total_principal == 0 else min(repaid / total_principal, 1)
    score = int(450 + (ratio * 400))
    risk_level = "LOW" if score >= 720 else "MEDIUM" if score >= 620 else "HIGH"
    rationale = f"Repayment ratio: {ratio:.2f}."
    return CreditScoreSnapshot.objects.create(group=member.group, member=member, score=score, risk_level=risk_level, rationale=rationale)


def create_group_risk_alert(group):
    defaulted = Loan.objects.filter(group=group, status=Loan.Status.DEFAULTED).count()
    if defaulted > 2:
        return RiskAlert.objects.create(
            group=group,
            severity=RiskAlert.Severity.HIGH,
            title="Rising default pattern",
            details=f"{defaulted} defaulted loans detected in this group.",
        )
    return None
