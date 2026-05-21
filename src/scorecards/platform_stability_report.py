from __future__ import annotations

import json

import pandas as pd

from src.common.paths import ensure_dir, project_path


def write_stability_report(forecast: pd.DataFrame) -> dict:
    payload = forecast.iloc[0].to_dict()
    out = ensure_dir(project_path("data/scorecards"))
    forecast.to_csv(out / "platform_stability_forecast.csv", index=False)
    (out / "platform_stability_forecast.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return payload
