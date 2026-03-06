import csv
from pathlib import Path

from django.conf import settings

from contributions.models import Contribution


def export_contribution_statement(group, fmt="XLSX"):
    reports_dir = Path(settings.MEDIA_ROOT) / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)
    filename = f"{group.id}-contributions.{ 'csv' if fmt == 'XLSX' else 'txt' }"
    filepath = reports_dir / filename
    rows = Contribution.objects.filter(group=group).values("contribution_month", "amount", "reference")
    with filepath.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Contribution Month", "Amount", "Reference"])
        for row in rows:
            writer.writerow([row["contribution_month"], row["amount"], row["reference"]])
    return str(filepath)
