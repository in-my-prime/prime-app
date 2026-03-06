from django.contrib import admin
from django.urls import include, path

try:
    from rest_framework.authtoken.views import obtain_auth_token
    DRF_ENABLED = True
except Exception:  # pragma: no cover
    DRF_ENABLED = False

urlpatterns = [
    path("", include("app.urls")),
    path("admin/", admin.site.urls),
]
if DRF_ENABLED:
    urlpatterns += [
        path("api/auth/token/", obtain_auth_token, name="api-token"),
        path("api/accounts/", include("accounts.urls")),
        path("api/groups/", include("groups.urls")),
        path("api/contributions/", include("contributions.urls")),
        path("api/loans/", include("loans.urls")),
        path("api/analytics/", include("analytics.urls")),
        path("api/payments/", include("payments.urls")),
        path("api/notifications/", include("notifications.urls")),
        path("api/meetings/", include("meetings.urls")),
        path("api/reports/", include("reports.urls")),
        path("api/billing/", include("billing.urls")),
    ]
