from __future__ import annotations


def simulate_recovery(confidence_score: int) -> str:
    return "likely_success" if confidence_score >= 75 else "needs_human_review"
