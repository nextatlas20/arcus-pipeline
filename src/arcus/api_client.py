"""Typed client for the Arcus control plane API."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterator


@dataclass
class Page:
    items: list[dict]
    cursor: str | None = None


class Client:
    def __init__(self, base_url: str, token: str):
        self.base_url = base_url.rstrip("/")
        self.token = token

    def list_runs(self, limit: int = 50) -> Iterator[dict]:
        cursor = None
        while True:
            page = self._fetch_page("/v1/runs", limit=limit, cursor=cursor)
            for item in page.items:
                yield item
            cursor = page.cursor
            if not cursor:
                break

    def _fetch_page(self, path: str, limit: int, cursor: str | None) -> Page:
        import requests

        params = {"limit": limit}
        if cursor:
            params["cursor"] = cursor
        response = requests.get(
            self.base_url + path,
            params=params,
            headers={"Authorization": f"Bearer {self.token}"},
            timeout=30,
        )
        response.raise_for_status()
        payload = response.json()
        return Page(items=payload.get("items", []), cursor=payload.get("next_cursor"))
