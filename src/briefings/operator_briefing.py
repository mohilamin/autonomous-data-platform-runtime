from __future__ import annotations

import pandas as pd

from src.briefings.markdown_exporter import write_markdown


def generate_operator_briefing(actions: pd.DataFrame) -> str:
    lines = ["# Operator Incident Briefing", ""]
    for row in actions.itertuples(index=False):
        lines.append(f"- {row.operator_name}: {row.recommended_action} for {row.incident_id} at confidence {row.confidence_score}.")
    content = "\n".join(lines)
    write_markdown("data/briefings/operator_incident_briefings.md", content)
    return content
