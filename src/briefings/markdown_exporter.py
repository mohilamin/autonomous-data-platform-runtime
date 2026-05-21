from __future__ import annotations

from pathlib import Path

from src.common.paths import ensure_dir, project_path


def write_markdown(path: str, content: str) -> Path:
    full = project_path(path)
    ensure_dir(full.parent)
    full.write_text(content, encoding="utf-8")
    return full
