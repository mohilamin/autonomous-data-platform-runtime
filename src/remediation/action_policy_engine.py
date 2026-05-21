from __future__ import annotations


def enforce_action_policy(action: str, severity: str) -> tuple[bool, str]:
    if action in {"rollback_model", "disable_ai_access"}:
        return severity in {"high", "critical"}, "requires owner approval"
    return True, "policy allows deterministic execution"
