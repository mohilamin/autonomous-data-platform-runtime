from __future__ import annotations


def consumer_count(ai_consumers: str) -> int:
    return len([consumer for consumer in str(ai_consumers).split(",") if consumer])
