from fastapi.testclient import TestClient

from src.api.main import app

client = TestClient(app)


def test_api_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_api_runtime_summary(built_runtime):
    response = client.get("/runtime-summary")
    assert response.status_code == 200
    assert "overall_runtime_score" in response.json()


def test_api_incidents(built_runtime):
    response = client.get("/incidents")
    assert response.status_code == 200
    assert len(response.json()) == 12


def test_api_incident_detail(built_runtime):
    response = client.get("/incidents/INC-0001")
    assert response.status_code == 200


def test_api_blast_radius(built_runtime):
    response = client.get("/blast-radius/INC-0001")
    assert response.status_code == 200
    assert "estimated_business_impact" in response.json()


def test_api_root_cause(built_runtime):
    response = client.get("/root-cause/INC-0001")
    assert response.status_code == 200
    assert "predicted_root_cause" in response.json()


def test_api_remediation(built_runtime):
    response = client.get("/remediation/INC-0001")
    assert response.status_code == 200
    assert "recommended_action" in response.json()


def test_api_operator_actions(built_runtime):
    response = client.get("/operator-actions")
    assert response.status_code == 200
    assert len(response.json()) == 12


def test_api_platform_stability(built_runtime):
    response = client.get("/platform-stability")
    assert response.status_code == 200
    assert "platform_stability_score" in response.json()


def test_api_executive_briefings(built_runtime):
    response = client.get("/executive-briefings")
    assert response.status_code == 200
    assert "markdown" in response.json()


def test_api_scorecards(built_runtime):
    response = client.get("/scorecards")
    assert response.status_code == 200
    assert "runtime" in response.json()


def test_api_simulate_incident():
    response = client.post("/simulate-incident", json={"incident_type": "demo", "severity": "high", "affected_data_product": "DP-001"})
    assert response.status_code == 200
    assert response.json()["status"] == "simulated"


def test_api_recommend_remediation():
    response = client.post("/recommend-remediation", json={"incident_type": "demo", "severity": "high", "affected_data_product": "DP-001"})
    assert response.status_code == 200
    assert "recommended_action" in response.json()


def test_api_simulate_operator_action():
    response = client.post(
        "/simulate-operator-action", json={"incident_type": "demo", "severity": "high", "affected_data_product": "DP-001"}
    )
    assert response.status_code == 200
    assert "operator" in response.json()
