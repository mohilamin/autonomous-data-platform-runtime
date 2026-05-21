from __future__ import annotations

import json

import pandas as pd
from fastapi import FastAPI, HTTPException

from src.api.schemas import IncidentSimulationRequest
from src.common.paths import project_path
from src.pipeline.run_all import run_pipeline

app = FastAPI(title="Autonomous Data Platform Runtime")


def _csv(path: str) -> list[dict]:
    full = project_path(path)
    return pd.read_csv(full).to_dict(orient="records") if full.exists() else []


def _json(path: str):
    full = project_path(path)
    return json.loads(full.read_text(encoding="utf-8")) if full.exists() else {}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "autonomous-data-platform-runtime"}


@app.get("/runtime-summary")
def runtime_summary() -> dict:
    return _json("data/scorecards/autonomous_runtime_scorecard.json")


@app.get("/incidents")
def incidents() -> list[dict]:
    return _csv("data/incidents/incidents.csv")


@app.get("/incidents/{incident_id}")
def incident_detail(incident_id: str) -> dict:
    for incident in incidents():
        if incident["incident_id"] == incident_id:
            return incident
    raise HTTPException(status_code=404, detail="Incident not found")


@app.get("/blast-radius/{incident_id}")
def blast_radius(incident_id: str) -> dict:
    for row in _csv("data/incidents/blast_radius_analysis.csv"):
        if row["incident_id"] == incident_id:
            return row
    raise HTTPException(status_code=404, detail="Blast radius not found")


@app.get("/root-cause/{incident_id}")
def root_cause(incident_id: str) -> dict:
    for row in _csv("data/scorecards/root_cause_prediction_report.csv"):
        if row["incident_id"] == incident_id:
            return row
    raise HTTPException(status_code=404, detail="Root cause not found")


@app.get("/remediation/{incident_id}")
def remediation(incident_id: str) -> dict:
    for row in _csv("data/remediation/remediation_recommendations.csv"):
        if row["incident_id"] == incident_id:
            return row
    raise HTTPException(status_code=404, detail="Remediation not found")


@app.get("/operator-actions")
def operator_actions() -> list[dict]:
    return _csv("data/decisions/autonomous_operator_actions.csv")


@app.get("/platform-stability")
def platform_stability() -> dict:
    return _json("data/scorecards/platform_stability_forecast.json")


@app.get("/executive-briefings")
def executive_briefings() -> dict:
    path = project_path("data/briefings/executive_incident_briefings.md")
    return {"markdown": path.read_text(encoding="utf-8") if path.exists() else ""}


@app.get("/scorecards")
def scorecards() -> dict:
    return {
        "runtime": _json("data/scorecards/autonomous_runtime_scorecard.json"),
        "recovery": _json("data/scorecards/platform_recovery_scorecard.json"),
        "stability": _json("data/scorecards/platform_stability_forecast.json"),
    }


@app.post("/simulate-incident")
def simulate_incident(request: IncidentSimulationRequest) -> dict:
    return {
        "status": "simulated",
        "incident_type": request.incident_type,
        "severity": request.severity,
        "affected_data_product": request.affected_data_product,
    }


@app.post("/recommend-remediation")
def recommend_remediation_endpoint(request: IncidentSimulationRequest) -> dict:
    return {"incident_type": request.incident_type, "recommended_action": "escalate_to_data_platform_team", "confidence_score": 82}


@app.post("/simulate-operator-action")
def simulate_operator_action(request: IncidentSimulationRequest) -> dict:
    return {"operator": "reliability_operator", "decision": "recommend_execution", "incident_type": request.incident_type}


@app.post("/run-runtime")
def run_runtime() -> dict[str, object]:
    return run_pipeline()
