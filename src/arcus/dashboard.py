"""Cost dashboards built on top of run metadata."""

from __future__ import annotations


def cost_breakdown(runs: list[dict]) -> dict[str, float]:
    totals: dict[str, float] = {}
    for run in runs:
        totals[run.get("stage", "unknown")] = totals.get(
            run.get("stage", "unknown"), 0.0
        ) + float(run.get("cost_usd", 0.0))
    return totals
