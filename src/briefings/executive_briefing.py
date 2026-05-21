from __future__ import annotations

import pandas as pd

from src.briefings.markdown_exporter import write_markdown


def generate_executive_briefing(incidents: pd.DataFrame, scorecard: dict) -> str:
    lines = ["# Executive Incident Briefing", "", f"Overall runtime score: {scorecard['overall_runtime_score']}", ""]
    for row in incidents.itertuples(index=False):
        lines.append(f"- {row.incident_id}: {row.incident_type} ({row.severity}) affecting {row.affected_data_products}.")
    content = "\n".join(lines)
    write_markdown("data/briefings/executive_incident_briefings.md", content)
    return content
