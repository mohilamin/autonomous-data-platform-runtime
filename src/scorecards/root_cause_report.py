from __future__ import annotations

import json

import pandas as pd

from src.common.paths import project_path


def write_root_cause_json(root_causes: pd.DataFrame) -> None:
    project_path("data/scorecards/root_cause_prediction_report.json").write_text(
        json.dumps(root_causes.to_dict(orient="records"), indent=2), encoding="utf-8"
    )
