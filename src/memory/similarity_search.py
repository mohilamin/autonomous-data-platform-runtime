from __future__ import annotations

import pandas as pd


def find_similar_memory(root_cause: str, memory: pd.DataFrame) -> dict:
    match = memory.loc[memory["root_cause"] == root_cause]
    return match.iloc[0].to_dict() if not match.empty else {}
