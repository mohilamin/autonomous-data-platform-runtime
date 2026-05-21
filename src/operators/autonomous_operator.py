from __future__ import annotations

import json

import pandas as pd

from src.common.paths import ensure_dir, project_path
from src.operators.operator_decision import operator_for_action


def generate_operator_actions(remediations: pd.DataFrame) -> pd.DataFrame:
    actions = remediations.copy()
    actions["operator_name"] = actions["recommended_action"].map(operator_for_action)
    actions["operator_decision"] = actions["safe_to_execute_flag"].map(
        lambda value: "recommend_execution" if value else "escalate_for_approval"
    )
    actions["decision_reason"] = actions["reason"]
    out = ensure_dir(project_path("data/decisions"))
    actions.to_csv(out / "autonomous_operator_actions.csv", index=False)
    (out / "operator_decision_history.json").write_text(json.dumps(actions.to_dict(orient="records"), indent=2), encoding="utf-8")
    return actions
