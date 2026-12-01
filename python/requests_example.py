#!/usr/bin/env python3
"""Drop-in Google Custom Search JSON API migration using Python requests."""

from __future__ import annotations

import os
import requests

BASE_URL = "https://api.specstream.ai/customsearch/v1"


def custom_search(query: str, *, num: int = 10, start: int = 1, date_restrict: str | None = None) -> dict:
    params: dict[str, str | int] = {
        "key": os.environ["SPECSTREAM_API_KEY"],
        "q": query,
        "num": num,
        "start": start,
    }
    if date_restrict:
        params["dateRestrict"] = date_restrict
    resp = requests.get(BASE_URL, params=params, timeout=15)
    resp.raise_for_status()
    return resp.json()


if __name__ == "__main__":
    data = custom_search("EU DORA ICT third-party risk register", num=5, date_restrict="y1")
    for item in data.get("items", []):
        print(f"{item['title']}\n  {item['link']}\n  {item.get('snippet', '')[:120]}\n")
