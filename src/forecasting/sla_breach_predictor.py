from __future__ import annotations


def predict_sla_breach(stability_score: int) -> bool:
    return stability_score < 70
