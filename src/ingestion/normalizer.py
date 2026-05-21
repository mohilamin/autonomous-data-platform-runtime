from __future__ import annotations

import pandas as pd

from src.common.paths import ensure_dir, project_path


def normalize_signals(signals: pd.DataFrame) -> pd.DataFrame:
    normalized = signals.copy()
    normalized["runtime_signal_key"] = normalized["system_name"] + "::" + normalized["signal_type"]
    ensure_dir(project_path("data/raw_signals"))
    normalized.to_csv(project_path("data/raw_signals/normalized_platform_signals.csv"), index=False)
    return normalized
