"""Text preprocessing utilities for support-ticket experiments."""
from __future__ import annotations
import re

def normalise_text(value: object) -> str:
    if value is None:
        return ""
    text = str(value).strip().lower()
    return re.sub(r"\\s+", " ", text)

def validate_text_column(records: list[dict], field: str) -> list[str]:
    return [normalise_text(row.get(field, "")) for row in records]
