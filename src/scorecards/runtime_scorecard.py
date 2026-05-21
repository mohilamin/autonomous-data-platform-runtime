from __future__ import annotations

import json

import pandas as pd

from src.common.paths import ensure_dir, project_path


def write_runtime_scorecard(triage: pd.DataFrame, root_causes: pd.DataFrame, remediations: pd.DataFrame, actions: pd.DataFrame) -> dict:
    scorecard = {
        "incident_triage_score": round(float(triage["incident_triage_score"].mean()), 2),
        "root_cause_confidence_score": round(float(root_causes["root_cause_confidence_score"].mean()), 2),
        "remediation_confidence_score": round(float(remediations["confidence_score"].mean()), 2),
        "recovery_safety_score": round(float(actions["safe_to_execute_flag"].mean() * 100), 2),
        "autonomous_operator_effectiveness_score": round(float((actions["operator_decision"] == "recommend_execution").mean() * 100), 2),
    }
    scorecard["overall_runtime_score"] = round(sum(scorecard.values()) / len(scorecard), 2)
    out = ensure_dir(project_path("data/scorecards"))
    pd.DataFrame([scorecard]).to_csv(out / "autonomous_runtime_scorecard.csv", index=False)
    (out / "autonomous_runtime_scorecard.json").write_text(json.dumps(scorecard, indent=2), encoding="utf-8")
    return scorecard
