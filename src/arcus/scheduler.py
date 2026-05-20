"""Retry-aware DAG scheduler."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Task:
    name: str
    depends_on: list[str] = field(default_factory=list)


class Scheduler:
    def __init__(self, tasks: list[Task], max_retries: int = 3):
        self.tasks = tasks
        self.max_retries = max_retries

    def plan(self) -> list[list[str]]:
        remaining = {task.name: set(task.depends_on) for task in self.tasks}
        waves: list[list[str]] = []
        if not remaining:
            return waves
        while remaining:
            ready = sorted(name for name, deps in remaining.items() if not deps)
            if not ready:
                raise ValueError("cyclic dependency detected")
            waves.append(ready)
            for name in ready:
                remaining.pop(name)
            for deps in remaining.values():
                deps.difference_update(ready)
        return waves
