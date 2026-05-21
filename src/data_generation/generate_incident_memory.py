from __future__ import annotations

import json

import pandas as pd

from src.common.logging import get_logger
from src.common.paths import ensure_dir, project_path

LOGGER = get_logger(__name__)


def generate_incident_memory() -> pd.DataFrame:
    rows = []
    for index, root_cause in enumerate(
        [
            "upstream_schema_drift",
            "late_source_data",
            "failed_data_contract",
            "feature_store_corruption",
            "stale_rag_documents",
            "model_drift",
            "metric_definition_conflict",
            "governance_policy_misconfiguration",
            "prompt_injection_attempt",
            "warehouse_table_staleness",
            "downstream_dependency_break",
        ],
        start=1,
    ):
        rows.append(
            {
                "memory_id": f"MEM-{index:04d}",
                "historical_incident_type": root_cause,
                "symptoms": f"Historical symptoms associated with {root_cause}.",
                "root_cause": root_cause,
                "remediation_action": "execute governed remediation and validate downstream recovery",
                "recovery_time_minutes": 20 + index * 5,
                "prevention_action": "add monitor, contract, or policy guardrail",
                "similar_signal_patterns": root_cause.replace("_", " "),
                "confidence_weight": round(0.65 + index * 0.02, 2),
            }
        )
    frame = pd.DataFrame(rows)
    out = ensure_dir(project_path("data/memory"))
    frame.to_csv(out / "historical_incident_memory.csv", index=False)
    (out / "historical_incident_memory.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    LOGGER.info("generated incident memory")
    return frame


def main() -> None:
    generate_incident_memory()


if __name__ == "__main__":
    main()
