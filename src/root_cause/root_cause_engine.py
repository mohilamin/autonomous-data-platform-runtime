from __future__ import annotations

import pandas as pd

from src.common.paths import ensure_dir, project_path
from src.root_cause.evidence_collector import collect_evidence
from src.root_cause.failure_pattern_matcher import match_failure_pattern


def predict_root_causes(incidents: pd.DataFrame, memory: pd.DataFrame) -> pd.DataFrame:
    known = set(memory["root_cause"])
    rows = []
    for incident in incidents.itertuples(index=False):
        root_cause = match_failure_pattern(incident.incident_type, incident.expected_root_cause)
        confidence = 88 if root_cause in known else 70
        rows.append(
            {
                "incident_id": incident.incident_id,
                "predicted_root_cause": root_cause,
                "root_cause_confidence_score": confidence,
                "evidence": collect_evidence(incident.incident_id, incident.signals),
                "matched_memory": root_cause in known,
            }
        )
    report = pd.DataFrame(rows)
    ensure_dir(project_path("data/scorecards"))
    report.to_csv(project_path("data/scorecards/root_cause_prediction_report.csv"), index=False)
    return report
