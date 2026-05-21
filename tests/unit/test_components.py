import pandas as pd

from src.blast_radius.consumer_impact import consumer_count
from src.blast_radius.downstream_impact import business_impact
from src.data_generation.generate_incident_memory import generate_incident_memory
from src.data_generation.generate_incidents import generate_incidents
from src.data_generation.generate_platform_signals import generate_platform_signals
from src.forecasting.risk_forecast import risk_forecast_band
from src.forecasting.sla_breach_predictor import predict_sla_breach
from src.forecasting.stability_forecast import forecast_platform_stability
from src.memory.similarity_search import find_similar_memory
from src.operators.operator_decision import operator_for_action
from src.remediation.action_policy_engine import enforce_action_policy
from src.remediation.recovery_plan import build_recovery_plan
from src.remediation.remediation_simulator import simulate_recovery
from src.root_cause.failure_pattern_matcher import match_failure_pattern
from src.triage.incident_grouping import group_incidents
from src.triage.severity_ranker import severity_rank


def test_generate_signals_count():
    assert len(generate_platform_signals()) == 1428


def test_generate_incidents_count():
    assert len(generate_incidents()) == 12


def test_generate_memory_count():
    assert len(generate_incident_memory()) >= 10


def test_severity_rank_critical():
    assert severity_rank("critical") == 4


def test_group_incidents_adds_group():
    grouped = group_incidents(generate_incidents())
    assert "incident_group" in grouped.columns


def test_consumer_count():
    assert consumer_count("a,b,c") == 3


def test_business_impact_critical():
    assert "executive" in business_impact("critical")


def test_match_failure_pattern():
    assert match_failure_pattern("x", "late_source_data") == "late_source_data"


def test_find_similar_memory():
    memory = generate_incident_memory()
    assert find_similar_memory("model_drift", memory)["root_cause"] == "model_drift"


def test_action_policy_rollback():
    safe, constraint = enforce_action_policy("rollback_model", "critical")
    assert safe
    assert "approval" in constraint


def test_recovery_plan_text():
    assert "validate" in build_recovery_plan("retry_pipeline")


def test_remediation_simulator_success():
    assert simulate_recovery(90) == "likely_success"


def test_operator_for_model():
    assert operator_for_action("rollback_model") == "mlops_operator"


def test_predict_sla_breach():
    assert predict_sla_breach(50)


def test_risk_forecast_band():
    assert risk_forecast_band(90) == "low"


def test_forecast_platform_stability_schema():
    actions = pd.DataFrame({"risk_level": ["critical", "high"], "safe_to_execute_flag": [True, False]})
    assert "platform_stability_score" in forecast_platform_stability(actions).columns
