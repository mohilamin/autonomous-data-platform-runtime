from __future__ import annotations

import pandas as pd

from src.common.paths import ensure_dir, project_path
from src.triage.severity_ranker import severity_rank


def triage_incidents(incidents: pd.DataFrame) -> pd.DataFrame:
    triage = incidents.copy()
    triage["severity_rank"] = triage["severity"].map(severity_rank)
    triage["triage_priority"] = triage["severity_rank"].rank(ascending=False, method="dense").astype(int)
    triage["incident_triage_score"] = (triage["severity_rank"] * 25).clip(upper=100)
    triage["triage_recommendation"] = triage["severity"].map(
        lambda sev: "Immediate response" if sev == "critical" else "Prioritize in next operator cycle"
    )
    ensure_dir(project_path("data/incidents"))
    triage.to_csv(project_path("data/incidents/triage_results.csv"), index=False)
    return triage
