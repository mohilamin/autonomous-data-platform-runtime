from __future__ import annotations

import yaml

from src.common.paths import project_path


def load_yaml(path: str) -> dict:
    return yaml.safe_load(project_path(path).read_text(encoding="utf-8")) or {}
