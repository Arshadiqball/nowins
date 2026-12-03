"""livecard — a model card built from your eval results."""
from __future__ import annotations

import re

_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def card(model: str, wins: list[str], losses: list[str], evidence_date: str) -> str:
    if not model.strip():
        raise ValueError("model required")
    if not _DATE.match(evidence_date):
        raise ValueError("evidence_date must be YYYY-MM-DD")
    if not wins and not losses:
        raise ValueError("at least one win or loss required")
    lines = [f"# {model.strip()}", "", f"Evidence date: {evidence_date}", "", "Won:"]
    lines.extend(f"- {item}" for item in wins) if wins else lines.append("- none")
    lines.append("")
    lines.append("Lost:")
    lines.extend(f"- {item}" for item in losses) if losses else lines.append("- none")
    lines.append("")
    return "\n".join(lines)
