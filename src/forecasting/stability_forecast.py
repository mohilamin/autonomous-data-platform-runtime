from __future__ import annotations

import pandas as pd

from src.common.paths import ensure_dir, project_path


def forecast_platform_stability(actions: pd.DataFrame) -> pd.DataFrame:
    score = max(0, 100 - int((actions["risk_level"] == "critical").sum()) * 8 - int((~actions["safe_to_execute_flag"]).sum()) * 5)
    report = pd.DataFrame(
        [{"forecast_window_hours": 24, "platform_stability_score": score, "forecast_status": "stable" if score >= 75 else "watch"}]
    )
    ensure_dir(project_path("data/forecasts"))
    report.to_csv(project_path("data/forecasts/platform_stability_forecast.csv"), index=False)
    return report
