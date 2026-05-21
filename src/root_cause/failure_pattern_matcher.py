from __future__ import annotations


def match_failure_pattern(incident_type: str, expected_root_cause: str) -> str:
    return expected_root_cause if expected_root_cause else f"probable_{incident_type}"
