from __future__ import annotations


def risk_forecast_band(score: int) -> str:
    return "low" if score >= 85 else "medium" if score >= 70 else "high"
