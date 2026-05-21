from __future__ import annotations

from src.blast_radius.impact_graph import analyze_blast_radius
from src.briefings.executive_briefing import generate_executive_briefing
from src.briefings.operator_briefing import generate_operator_briefing
from src.common.logging import get_logger
from src.data_generation.generate_incident_memory import generate_incident_memory
from src.data_generation.generate_incidents import generate_incidents
from src.data_generation.generate_platform_signals import generate_platform_signals
from src.forecasting.stability_forecast import forecast_platform_stability
from src.ingestion.loaders import load_incidents, load_memory, load_signals
from src.ingestion.normalizer import normalize_signals
from src.ingestion.warehouse_loader import load_runtime_warehouse
from src.operators.autonomous_operator import generate_operator_actions
from src.remediation.recommendation_engine import recommend_remediation
from src.root_cause.root_cause_engine import predict_root_causes
from src.scorecards.operator_action_report import write_operator_action_report
from src.scorecards.platform_stability_report import write_stability_report
from src.scorecards.recovery_scorecard import write_recovery_scorecard
from src.scorecards.root_cause_report import write_root_cause_json
from src.scorecards.runtime_scorecard import write_runtime_scorecard
from src.triage.incident_grouping import group_incidents
from src.triage.incident_triage import triage_incidents

LOGGER = get_logger(__name__)


def run_pipeline() -> dict[str, object]:
    generate_platform_signals()
    generate_incidents()
    generate_incident_memory()
    signals = load_signals()
    incidents = load_incidents()
    memory = load_memory()
    normalized = normalize_signals(signals)
    grouped = group_incidents(incidents)
    triage = triage_incidents(grouped)
    blast_radius = analyze_blast_radius(triage)
    root_causes = predict_root_causes(triage, memory)
    remediations = recommend_remediation(triage, root_causes)
    actions = generate_operator_actions(remediations)
    forecast = forecast_platform_stability(actions)
    runtime_scorecard = write_runtime_scorecard(triage, root_causes, remediations, actions)
    write_recovery_scorecard(remediations)
    write_root_cause_json(root_causes)
    write_operator_action_report(actions)
    write_stability_report(forecast)
    generate_executive_briefing(triage, runtime_scorecard)
    generate_operator_briefing(actions)
    load_runtime_warehouse(
        {
            "platform_signals": signals,
            "incidents": incidents,
            "historical_memory": memory,
            "triage_results": triage,
            "blast_radius": blast_radius,
            "root_cause_predictions": root_causes,
            "remediation_recommendations": remediations,
            "operator_actions": actions,
            "stability_forecasts": forecast,
            "scorecards": forecast,
            "normalized_signals": normalized,
        }
    )
    LOGGER.info("autonomous runtime pipeline complete")
    return {"incidents": int(len(incidents)), "overall_runtime_score": runtime_scorecard["overall_runtime_score"]}


def main() -> None:
    run_pipeline()


if __name__ == "__main__":
    main()
