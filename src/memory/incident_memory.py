from __future__ import annotations

from src.ingestion.loaders import load_memory


def get_incident_memory():
    return load_memory()
