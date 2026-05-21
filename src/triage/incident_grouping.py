from __future__ import annotations

import pandas as pd


def group_incidents(incidents: pd.DataFrame) -> pd.DataFrame:
    grouped = incidents.copy()
    grouped["incident_group"] = grouped["affected_data_products"].astype(str)
    return grouped
