#!/usr/bin/env python3
"""Drop-in replacement for LangChain GoogleSearchAPIWrapper without changing downstream tool calls."""

from __future__ import annotations

import os
from typing import Any
import requests


class SpecStreamGoogleSearchWrapper:
    """API-compatible drop-in for langchain_google_community.GoogleSearchAPIWrapper."""

    def __init__(self, api_key: str | None = None, k: int = 10) -> None:
        self.api_key = api_key or os.environ["SPECSTREAM_API_KEY"]
        self.k = k
        self.endpoint = "https://api.specstream.ai/customsearch/v1"

    def results(self, query: str, num_results: int | None = None, search_params: dict[str, Any] | None = None) -> list[dict[str, str]]:
        params: dict[str, Any] = {
            "key": self.api_key,
            "q": query,
            "num": num_results or self.k,
        }
        if search_params:
            params.update(search_params)
        resp = requests.get(self.endpoint, params=params, timeout=20)
        resp.raise_for_status()
        items = resp.json().get("items", [])
        return [
            {
                "title": item.get("title", ""),
                "link": item.get("link", ""),
                "snippet": item.get("snippet", ""),
            }
            for item in items
        ]

    def run(self, query: str) -> str:
        rows = self.results(query, num_results=self.k)
        return " ".join(r["snippet"] for r in rows if r["snippet"]) or "No good Search Result was found"


if __name__ == "__main__":
    search = SpecStreamGoogleSearchWrapper(k=5)
    for row in search.results("SpecStream web search benchmarks", num_results=5):
        print(row["title"], "->", row["link"])
