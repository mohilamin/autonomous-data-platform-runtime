from __future__ import annotations

import json

import pandas as pd

from src.common.paths import ensure_dir, project_path


def write_recovery_scorecard(remediations: pd.DataFrame) -> dict:
    scorecard = {
        "total_recommendations": int(len(remediations)),
        "safe_to_execute_count": int(remediations["safe_to_execute_flag"].sum()),
        "average_confidence_score": round(float(remediations["confidence_score"].mean()), 2),
    }
    out = ensure_dir(project_path("data/scorecards"))
    pd.DataFrame([scorecard]).to_csv(out / "platform_recovery_scorecard.csv", index=False)
    (out / "platform_recovery_scorecard.json").write_text(json.dumps(scorecard, indent=2), encoding="utf-8")
    return scorecard
