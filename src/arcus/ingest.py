"""Ingest helpers for source extracts."""

from __future__ import annotations

import json
from pathlib import Path


def read_manifest(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def resume_offset(manifest: dict, workdir: str) -> int:
    """Return the first batch index that has not been loaded yet."""
    checkpoint = Path(workdir) / "checkpoint.json"
    if not checkpoint.exists():
        return 0
    with open(checkpoint, "r", encoding="utf-8") as handle:
        state = json.load(handle)
    return int(state.get("next_batch", 0))


def save_checkpoint(workdir: str, next_batch: int) -> None:
    path = Path(workdir) / "checkpoint.json"
    path.write_text(json.dumps({"next_batch": next_batch}), encoding="utf-8")
