from __future__ import annotations


def business_impact(severity: str) -> str:
    return "executive reporting and AI consumers impacted" if severity == "critical" else "data product owner remediation required"
