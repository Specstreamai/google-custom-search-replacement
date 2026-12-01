#!/usr/bin/env python3
"""Minimal override for codebases using google-api-python-client customsearch v1."""

from __future__ import annotations

import os
import requests


def build_specstream_cse(developer_key: str | None = None):
    """Drop-in object matching googleapiclient.discovery.build('customsearch', 'v1').cse().list(...).execute()."""
    key = developer_key or os.environ["SPECSTREAM_API_KEY"]

    class _Request:
        def __init__(self, params: dict) -> None:
            self._params = {**params, "key": key}

        def execute(self) -> dict:
            resp = requests.get("https://api.specstream.ai/customsearch/v1", params=self._params, timeout=20)
            resp.raise_for_status()
            return resp.json()

    class _Cse:
        def list(self, **kwargs) -> _Request:
            return _Request(kwargs)

        def siterestrict(self) -> "_Cse":
            return self

    class _Service:
        def cse(self) -> _Cse:
            return _Cse()

    return _Service()


if __name__ == "__main__":
    service = build_specstream_cse()
    res = service.cse().list(q="OpenAI Anthropic SaaS subprocessors 2026", cx="unused", num=5).execute()
    print("totalResults:", res.get("searchInformation", {}).get("totalResults"))
    for item in res.get("items", []):
        print("-", item["title"], item["link"])
