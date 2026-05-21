from __future__ import annotations

import pandas as pd

from src.common.paths import project_path


def load_signals() -> pd.DataFrame:
    return pd.read_csv(project_path("data/raw_signals/platform_signals.csv"))


def load_incidents() -> pd.DataFrame:
    return pd.read_csv(project_path("data/incidents/incidents.csv"))


def load_memory() -> pd.DataFrame:
    return pd.read_csv(project_path("data/memory/historical_incident_memory.csv"))
