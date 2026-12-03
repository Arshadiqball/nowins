"""A model card is kept only when it records at least one win."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['livecard']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import livecard

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, wins, losses):
    text = livecard.card("small", wins, losses, "2026-06-01")
    if not wins:
        return _refuse("no wins")
    return _keep(directory, text)
