# Digital Chama + Investment Tracking

Production-oriented Django SaaS scaffold for Kenyan savings/investment groups (chamas), including group operations, loans, AI insights, M-Pesa workflow scaffolding, subscriptions, notifications, reporting, and Celery background processing.

## Included Modules

- `accounts/`: custom user model, profile, auth APIs, demo seed command
- `groups/`: chamas, memberships, invites, role model (Admin/Treasurer/Member)
- `contributions/`: contributions, welfare fund, expenses, merry-go-round payouts
- `loans/`: loan lifecycle and repayments
- `analytics/`: contribution trend prediction, credit score snapshots, risk alerts
- `payments/`: M-Pesa STK scaffolding, callback logs, reconciliation records
- `notifications/`: notification preferences + queueable email/SMS/push tasks
- `meetings/`: meetings, attendance, announcements
- `reports/`: audit logs, statement export artifacts
- `billing/`: free/basic/premium plans, subscriptions, invoices

## RBAC Policy

- `Admin`: full control in own group, including membership and invite management.
- `Treasurer`: financial and operations write access (contributions, loans, meetings, payments, reports).
- `Member`: read access across group resources; restricted on privileged write actions.
- Platform plan management (`/api/billing/plans/`) is restricted to system admin users.

## Tech Stack

- Django + Django REST Framework
- PostgreSQL
- Celery + Redis
- scikit-learn for ML analytics
- Docker + Gunicorn + WhiteNoise

## Local Setup

1. Create and activate a virtual env.
2. Install dependencies:
   - `pip install -r requirements.txt`
3. Configure environment:
   - Copy `.env.example` to `.env` and update values.
4. Create DB migrations:
   - `python manage.py makemigrations accounts groups contributions loans analytics payments notifications meetings reports billing`
5. Run migrations:
   - `python manage.py migrate`
6. Seed example data:
   - `python manage.py seed_demo`
7. Run app:
   - `python manage.py runserver`

## Test and CI

- Local tests:
  - `python manage.py test`
- CI pipeline:
  - `.github/workflows/ci.yml`
  - Runs install, migration drift check, `check`, and test suite.

## Docker Setup

1. Copy `.env.example` to `.env`.
2. Start full stack:
   - `docker compose up --build`
3. Services:
   - Web: `http://localhost:8000`
   - PostgreSQL: `localhost:5432`
   - Redis: `localhost:6379`

## API Overview

- Auth:
  - `POST /api/accounts/register/`
  - `POST /api/accounts/login/`
  - `POST /api/auth/token/`
- Groups:
  - `/api/groups/chamas/`
  - `/api/groups/memberships/`
- Contributions:
  - `/api/contributions/items/`
  - `/api/contributions/rotational-payouts/`
- Loans:
  - `/api/loans/items/`
  - `/api/loans/repayments/`
- Analytics:
  - `/api/analytics/predictions/run-member-prediction/`
  - `/api/analytics/credit-scores/run-credit-score/`
  - `/api/analytics/risk-alerts/run-group-risk/`
- Payments:
  - `/api/payments/requests/{id}/stk-push/`
  - `/api/payments/mpesa-callback/`
- Billing:
  - `/api/billing/plans/`
  - `/api/billing/subscriptions/`

## Production Deployment Notes

- Configure `DATABASE_URL` to managed PostgreSQL.
- Set `DJANGO_DEBUG=False`, `DJANGO_ALLOWED_HOSTS`, and strong `DJANGO_SECRET_KEY`.
- Configure HTTPS termination at reverse proxy (Nginx/ALB) and set:
  - `DJANGO_SECURE_SSL_REDIRECT=True`
  - `DJANGO_SECURE_HSTS_SECONDS=31536000`
- Set proper `FIELD_ENCRYPTION_KEY` for sensitive payload encryption.
- Run dedicated Celery worker and Redis.
- Add provider adapters for SMS/push and live M-Pesa endpoints.
- Store media/reports on S3-compatible storage for scale.
