from __future__ import annotations


def collect_evidence(incident_id: str, signals: str) -> str:
    return f"Incident {incident_id} matched signals: {signals}"
