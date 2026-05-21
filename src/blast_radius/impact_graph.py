from __future__ import annotations

import json

import pandas as pd

from src.blast_radius.consumer_impact import consumer_count
from src.blast_radius.downstream_impact import business_impact
from src.common.paths import ensure_dir, project_path


def analyze_blast_radius(incidents: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for incident in incidents.itertuples(index=False):
        rows.append(
            {
                "incident_id": incident.incident_id,
                "affected_systems": incident.affected_systems,
                "affected_data_products": incident.affected_data_products,
                "affected_metrics": incident.affected_metrics,
                "affected_ai_consumers": incident.affected_ai_consumers,
                "affected_dashboards": "executive_command_center",
                "affected_executive_reports": "weekly_platform_health",
                "severity": incident.severity,
                "estimated_business_impact": business_impact(incident.severity),
                "downstream_dependency_count": consumer_count(incident.affected_ai_consumers) + 2,
                "recommended_containment": "contain upstream failure and restrict affected consumers",
            }
        )
    report = pd.DataFrame(rows)
    out = ensure_dir(project_path("data/incidents"))
    report.to_csv(out / "blast_radius_analysis.csv", index=False)
    (out / "blast_radius_analysis.json").write_text(json.dumps(report.to_dict(orient="records"), indent=2), encoding="utf-8")
    return report
