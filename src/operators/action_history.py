from __future__ import annotations

from src.common.paths import project_path


def action_history_path() -> str:
    return str(project_path("data/decisions/autonomous_operator_actions.csv"))
