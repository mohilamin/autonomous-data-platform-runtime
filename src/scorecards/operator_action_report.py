from __future__ import annotations

import json

import pandas as pd

from src.common.paths import ensure_dir, project_path


def write_operator_action_report(actions: pd.DataFrame) -> dict:
    summary = {
        "total_actions": int(len(actions)),
        "execution_recommended": int((actions["operator_decision"] == "recommend_execution").sum()),
    }
    out = ensure_dir(project_path("data/scorecards"))
    actions.to_csv(out / "operator_action_report.csv", index=False)
    (out / "operator_action_report.json").write_text(
        json.dumps({"summary": summary, "actions": actions.to_dict(orient="records")}, indent=2), encoding="utf-8"
    )
    return summary
