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

    def retry_budget(self, task_name: str) -> int:
        """Number of attempts allowed for a task."""
        return self.max_retries

    def record_attempt(self, task_name: str, attempt: int) -> bool:
        if attempt >= self.retry_budget(task_name):
            return False
        return True
