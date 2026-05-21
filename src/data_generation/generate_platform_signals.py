from __future__ import annotations

import numpy as np
import pandas as pd

from src.common.logging import get_logger
from src.common.paths import ensure_dir, project_path
from src.common.time import utc_now_iso

LOGGER = get_logger(__name__)
SYSTEMS = [
    "data_quality_command_center",
    "enterprise_rag_evaluation_lab",
    "payments_fraud_feature_store_mlops",
    "pipeline_reliability_incident_lab",
    "semantic_metrics_trust_layer",
    "ai_data_governance_gateway",
    "enterprise_data_platform_command_center",
]
SIGNALS = [
    "data_quality_score",
    "data_freshness_status",
    "pipeline_sla_status",
    "schema_drift_count",
    "incident_count",
    "semantic_metric_trust_score",
    "metric_conflict_count",
    "ai_governance_risk_score",
    "policy_violation_count",
    "rag_hallucination_risk",
    "rag_citation_coverage",
    "fraud_model_drift_score",
    "feature_store_quality_score",
    "model_performance_score",
    "data_contract_failure_count",
    "prompt_injection_block_count",
    "platform_health_score",
]


def _status(value: float, signal_type: str) -> tuple[str, str]:
    risk_like = any(token in signal_type for token in ["risk", "count", "drift", "failure"])
    if risk_like:
        return (
            ("critical", "critical")
            if value >= 75
            else ("degraded", "high")
            if value >= 50
            else ("watch", "medium")
            if value >= 25
            else ("healthy", "low")
        )
    return (
        ("healthy", "low")
        if value >= 85
        else ("watch", "medium")
        if value >= 70
        else ("degraded", "high")
        if value >= 50
        else ("critical", "critical")
    )


def generate_platform_signals() -> pd.DataFrame:
    rng = np.random.default_rng(42)
    rows = []
    data_products = [f"DP-{index:03d}" for index in range(1, 13)]
    for system in SYSTEMS:
        for product in data_products:
            for signal_type in SIGNALS:
                value = float(np.clip(rng.normal(80, 15), 0, 100))
                if any(token in signal_type for token in ["risk", "count", "drift", "failure"]):
                    value = float(np.clip(rng.normal(25, 18), 0, 100))
                status, severity = _status(value, signal_type)
                rows.append(
                    {
                        "signal_id": f"SIG-{len(rows) + 1:05d}",
                        "system_name": system,
                        "data_product_id": product,
                        "signal_type": signal_type,
                        "signal_value": round(value, 2),
                        "threshold": 75,
                        "status": status,
                        "severity": severity,
                        "measured_at": utc_now_iso(),
                        "owner": f"{system}_owner",
                        "recommended_action": "Investigate signal." if status in {"degraded", "critical"} else "Monitor.",
                    }
                )
    frame = pd.DataFrame(rows)
    out = ensure_dir(project_path("data/raw_signals"))
    frame.to_csv(out / "platform_signals.csv", index=False)
    LOGGER.info("generated platform signals")
    return frame


def main() -> None:
    generate_platform_signals()


if __name__ == "__main__":
    main()
