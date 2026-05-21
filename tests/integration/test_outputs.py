from pathlib import Path

import pandas as pd


def test_full_pipeline_execution(built_runtime):
    assert built_runtime["incidents"] == 12


def test_platform_signals_exist(built_runtime):
    assert Path("data/raw_signals/platform_signals.csv").exists()


def test_signal_row_count(built_runtime):
    assert len(pd.read_csv("data/raw_signals/platform_signals.csv")) == 1428


def test_incidents_exist(built_runtime):
    assert Path("data/incidents/incidents.csv").exists()


def test_incident_manifest_exists(built_runtime):
    assert Path("data/incidents/injected_incident_manifest.json").exists()


def test_incident_count(built_runtime):
    assert len(pd.read_csv("data/incidents/incidents.csv")) == 12


def test_memory_exists(built_runtime):
    assert Path("data/memory/historical_incident_memory.csv").exists()


def test_memory_json_exists(built_runtime):
    assert Path("data/memory/historical_incident_memory.json").exists()


def test_memory_count(built_runtime):
    assert len(pd.read_csv("data/memory/historical_incident_memory.csv")) >= 10


def test_normalized_signals_exist(built_runtime):
    assert Path("data/raw_signals/normalized_platform_signals.csv").exists()


def test_triage_results_exist(built_runtime):
    assert Path("data/incidents/triage_results.csv").exists()


def test_triage_score_range(built_runtime):
    triage = pd.read_csv("data/incidents/triage_results.csv")
    assert triage["incident_triage_score"].between(0, 100).all()


def test_blast_radius_csv_exists(built_runtime):
    assert Path("data/incidents/blast_radius_analysis.csv").exists()


def test_blast_radius_json_exists(built_runtime):
    assert Path("data/incidents/blast_radius_analysis.json").exists()


def test_blast_radius_has_dependencies(built_runtime):
    blast = pd.read_csv("data/incidents/blast_radius_analysis.csv")
    assert (blast["downstream_dependency_count"] > 0).all()


def test_root_cause_csv_exists(built_runtime):
    assert Path("data/scorecards/root_cause_prediction_report.csv").exists()


def test_root_cause_json_exists(built_runtime):
    assert Path("data/scorecards/root_cause_prediction_report.json").exists()


def test_root_cause_confidence_range(built_runtime):
    report = pd.read_csv("data/scorecards/root_cause_prediction_report.csv")
    assert report["root_cause_confidence_score"].between(0, 100).all()


def test_remediation_output_exists(built_runtime):
    assert Path("data/remediation/remediation_recommendations.csv").exists()


def test_remediation_has_actions(built_runtime):
    report = pd.read_csv("data/remediation/remediation_recommendations.csv")
    assert report["recommended_action"].notna().all()


def test_operator_actions_exist(built_runtime):
    assert Path("data/decisions/autonomous_operator_actions.csv").exists()


def test_operator_history_exists(built_runtime):
    assert Path("data/decisions/operator_decision_history.json").exists()


def test_operator_actions_have_operators(built_runtime):
    actions = pd.read_csv("data/decisions/autonomous_operator_actions.csv")
    assert actions["operator_name"].notna().all()


def test_forecast_exists(built_runtime):
    assert Path("data/forecasts/platform_stability_forecast.csv").exists()


def test_runtime_scorecard_exists(built_runtime):
    assert Path("data/scorecards/autonomous_runtime_scorecard.json").exists()


def test_recovery_scorecard_exists(built_runtime):
    assert Path("data/scorecards/platform_recovery_scorecard.json").exists()


def test_operator_report_exists(built_runtime):
    assert Path("data/scorecards/operator_action_report.json").exists()


def test_stability_scorecard_exists(built_runtime):
    assert Path("data/scorecards/platform_stability_forecast.json").exists()


def test_executive_briefing_exists(built_runtime):
    assert Path("data/briefings/executive_incident_briefings.md").exists()


def test_operator_briefing_exists(built_runtime):
    assert Path("data/briefings/operator_incident_briefings.md").exists()


def test_executive_briefing_mentions_runtime(built_runtime):
    assert "Overall runtime score" in Path("data/briefings/executive_incident_briefings.md").read_text()


def test_duckdb_warehouse_exists(built_runtime):
    assert Path("data/warehouse/autonomous_runtime.duckdb").exists()


def test_runtime_score_between_zero_and_100(built_runtime):
    scorecard = pd.read_csv("data/scorecards/autonomous_runtime_scorecard.csv")
    assert scorecard["overall_runtime_score"].between(0, 100).all()


def test_recovery_score_has_safe_count(built_runtime):
    scorecard = pd.read_csv("data/scorecards/platform_recovery_scorecard.csv")
    assert "safe_to_execute_count" in scorecard.columns


def test_forecast_score_range(built_runtime):
    forecast = pd.read_csv("data/scorecards/platform_stability_forecast.csv")
    assert forecast["platform_stability_score"].between(0, 100).all()
