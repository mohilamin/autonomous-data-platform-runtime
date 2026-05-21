from __future__ import annotations

import json

import pandas as pd

from src.common.logging import get_logger
from src.common.paths import ensure_dir, project_path
from src.common.time import utc_now_iso

LOGGER = get_logger(__name__)
INCIDENT_TYPES = [
    ("pipeline_sla_breach", "critical", "pipeline_reliability_incident_lab", "DP-012", "late_source_data", "retry_pipeline"),
    (
        "schema_drift_breaking_metric",
        "high",
        "semantic_metrics_trust_layer,pipeline_reliability_incident_lab",
        "DP-008",
        "upstream_schema_drift",
        "refresh_semantic_model",
    ),
    ("rag_hallucination_spike", "high", "enterprise_rag_evaluation_lab", "DP-005", "stale_rag_documents", "recompute_embeddings"),
    ("fraud_model_drift", "critical", "payments_fraud_feature_store_mlops", "DP-003", "model_drift", "rollback_model"),
    ("feature_store_quality_drop", "high", "payments_fraud_feature_store_mlops", "DP-004", "feature_store_corruption", "pause_pipeline"),
    ("ai_policy_violation", "critical", "ai_data_governance_gateway", "DP-007", "governance_policy_misconfiguration", "disable_ai_access"),
    ("data_contract_failure", "high", "data_quality_command_center", "DP-009", "failed_data_contract", "quarantine_dataset"),
    (
        "semantic_metric_conflict",
        "high",
        "semantic_metrics_trust_layer",
        "DP-008",
        "metric_definition_conflict",
        "freeze_metric_certification",
    ),
    ("prompt_injection_attack", "critical", "ai_data_governance_gateway", "DP-007", "prompt_injection_attempt", "disable_ai_access"),
    ("data_freshness_outage", "high", "data_quality_command_center", "DP-001", "warehouse_table_staleness", "rerun_backfill"),
    (
        "downstream_dashboard_mismatch",
        "medium",
        "enterprise_data_platform_command_center",
        "DP-012",
        "downstream_dependency_break",
        "notify_business_owner",
    ),
    (
        "governance_control_failure",
        "critical",
        "ai_data_governance_gateway",
        "DP-007",
        "governance_policy_misconfiguration",
        "escalate_to_ai_governance_team",
    ),
]


def generate_incidents() -> pd.DataFrame:
    rows = []
    for index, (incident_type, severity, systems, product, root_cause, action) in enumerate(INCIDENT_TYPES, start=1):
        rows.append(
            {
                "incident_id": f"INC-{index:04d}",
                "incident_type": incident_type,
                "severity": severity,
                "affected_systems": systems,
                "affected_data_products": product,
                "affected_metrics": "platform_health_score,ai_readiness_score",
                "affected_ai_consumers": "executive_agents,analytics_copilot",
                "detected_at": utc_now_iso(),
                "signals": f"{incident_type}_signal",
                "initial_symptoms": f"Synthetic symptoms for {incident_type}.",
                "known_context": "Synthetic runtime context only.",
                "expected_root_cause": root_cause,
                "expected_recommended_action": action,
            }
        )
    out = ensure_dir(project_path("data/incidents"))
    frame = pd.DataFrame(rows)
    frame.to_csv(out / "incidents.csv", index=False)
    (out / "injected_incident_manifest.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    LOGGER.info("generated incidents")
    return frame


def main() -> None:
    generate_incidents()


if __name__ == "__main__":
    main()
