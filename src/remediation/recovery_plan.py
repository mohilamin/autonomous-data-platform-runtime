from __future__ import annotations


def build_recovery_plan(action: str) -> str:
    return f"Execute {action}, validate downstream health, and update incident postmortem."
