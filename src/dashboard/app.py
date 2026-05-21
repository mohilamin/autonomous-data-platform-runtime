from __future__ import annotations

import json

import pandas as pd
import streamlit as st

from src.common.paths import project_path


def _csv(path: str) -> pd.DataFrame:
    full = project_path(path)
    return pd.read_csv(full) if full.exists() else pd.DataFrame()


def _json(path: str) -> dict:
    full = project_path(path)
    return json.loads(full.read_text(encoding="utf-8")) if full.exists() else {}


st.set_page_config(page_title="Autonomous Data Platform Runtime", layout="wide")
st.title("Autonomous Data Platform Runtime")
runtime = _json("data/scorecards/autonomous_runtime_scorecard.json")
tabs = st.tabs(
    [
        "Executive Overview",
        "Runtime Health",
        "Incident Triage",
        "Blast Radius Analysis",
        "Root Cause Predictions",
        "Remediation Recommendations",
        "Autonomous Operator Actions",
        "Platform Stability Forecast",
        "Historical Incident Memory",
        "Executive Briefings",
        "Scorecards",
    ]
)
with tabs[0]:
    c1, c2, c3 = st.columns(3)
    c1.metric("Overall Runtime Score", runtime.get("overall_runtime_score", 0))
    c2.metric("Root Cause Confidence", runtime.get("root_cause_confidence_score", 0))
    c3.metric("Recovery Safety", runtime.get("recovery_safety_score", 0))
with tabs[1]:
    st.json(runtime)
with tabs[2]:
    st.dataframe(_csv("data/incidents/triage_results.csv"), use_container_width=True)
with tabs[3]:
    st.dataframe(_csv("data/incidents/blast_radius_analysis.csv"), use_container_width=True)
with tabs[4]:
    st.dataframe(_csv("data/scorecards/root_cause_prediction_report.csv"), use_container_width=True)
with tabs[5]:
    st.dataframe(_csv("data/remediation/remediation_recommendations.csv"), use_container_width=True)
with tabs[6]:
    st.dataframe(_csv("data/decisions/autonomous_operator_actions.csv"), use_container_width=True)
with tabs[7]:
    st.json(_json("data/scorecards/platform_stability_forecast.json"))
with tabs[8]:
    st.dataframe(_csv("data/memory/historical_incident_memory.csv"), use_container_width=True)
with tabs[9]:
    path = project_path("data/briefings/executive_incident_briefings.md")
    st.markdown(path.read_text(encoding="utf-8") if path.exists() else "")
with tabs[10]:
    st.json(_json("data/scorecards/platform_recovery_scorecard.json"))
