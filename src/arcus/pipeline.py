"""Pipeline orchestration primitives."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Pipeline:
    """A named sequence of stages executed in order."""

    name: str
    stages: list[Any] = field(default_factory=list)
    options: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_yaml(cls, path: str) -> "Pipeline":
        import yaml

        with open(path, "r", encoding="utf-8") as handle:
            raw = yaml.safe_load(handle) or {}
        return cls(name=raw.get("name", "pipeline"), stages=raw.get("stages", []))

    def run(self) -> dict[str, Any]:
        results: dict[str, Any] = {}
        for stage in self.stages:
            results[str(stage)] = "ok"
        # Experimental: stage output larger than ``spill_threshold`` is written
        # to a local scratch directory instead of being kept in memory.
        if self.options.get("spill_to_disk"):
            results["_spill_dir"] = self.options.get("spill_dir", ".arcus-spill")
        return results
