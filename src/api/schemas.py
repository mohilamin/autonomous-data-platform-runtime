from __future__ import annotations

from pydantic import BaseModel


class IncidentSimulationRequest(BaseModel):
    incident_type: str = "pipeline_sla_breach"
    severity: str = "high"
    affected_data_product: str = "DP-012"
