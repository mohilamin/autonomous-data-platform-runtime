from __future__ import annotations

import pandas as pd

from src.common.paths import ensure_dir, project_path
from src.remediation.action_policy_engine import enforce_action_policy


def recommend_remediation(incidents: pd.DataFrame, root_causes: pd.DataFrame) -> pd.DataFrame:
    rows = []
    merged = incidents.merge(root_causes, on="incident_id", how="left")
    for incident in merged.itertuples(index=False):
        action = incident.expected_recommended_action
        safe, constraint = enforce_action_policy(action, incident.severity)
        confidence = min(99, int(incident.root_cause_confidence_score) - (5 if not safe else 0))
        rows.append(
            {
                "action_id": f"ACT-{len(rows) + 1:04d}",
                "incident_id": incident.incident_id,
                "recommended_action": action,
                "confidence_score": confidence,
                "risk_level": incident.severity,
                "expected_recovery_minutes": 30 + len(rows) * 3,
                "required_approvals": constraint,
                "governance_constraints": constraint,
                "evidence": incident.evidence,
                "reason": f"Root cause {incident.predicted_root_cause} maps to {action}.",
                "safe_to_execute_flag": safe,
            }
        )
    report = pd.DataFrame(rows)
    ensure_dir(project_path("data/remediation"))
    report.to_csv(project_path("data/remediation/remediation_recommendations.csv"), index=False)
    return report
