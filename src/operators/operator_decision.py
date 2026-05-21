from __future__ import annotations


def operator_for_action(action: str) -> str:
    if "model" in action:
        return "mlops_operator"
    if "ai" in action:
        return "governance_operator"
    if "embedding" in action:
        return "rag_quality_operator"
    if "metric" in action:
        return "semantic_metrics_operator"
    return "reliability_operator"
