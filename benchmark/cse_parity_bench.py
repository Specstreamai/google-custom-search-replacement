#!/usr/bin/env python3
"""Verify Google Custom Search JSON schema parity and measure latency on SpecStream /customsearch/v1."""

from __future__ import annotations

import os
import statistics
import time
import requests

QUERIES = [
    "PostgreSQL 18 release notes",
    "EU DORA ICT third party risk register",
    "Anthropic subprocessor list",
    "NIST post quantum cryptography standards",
    "Stripe webhook signature verification",
    "Kubernetes gateway API v1.2",
    "Python 3.13 free threaded mode",
    "RFC 9110 HTTP semantics",
]

REQUIRED_TOP = {"kind", "url", "queries", "searchInformation", "items"}
REQUIRED_ITEM = {"kind", "title", "htmlTitle", "link", "displayLink", "snippet", "htmlSnippet", "pagemap"}


def main() -> None:
    key = os.environ.get("SPECSTREAM_API_KEY")
    if not key:
        raise SystemExit("Set SPECSTREAM_API_KEY (get $2 free credit at https://specstream.ai/workspace)")

    latencies_ms = []
    parity_ok = 0
    for q in QUERIES:
        t0 = time.perf_counter()
        r = requests.get(
            "https://api.specstream.ai/customsearch/v1",
            params={"key": key, "q": q, "num": 10},
            timeout=20,
        )
        dt = (time.perf_counter() - t0) * 1000.0
        r.raise_for_status()
        body = r.json()
        latencies_ms.append(dt)
        items = body.get("items", [])
        top_ok = REQUIRED_TOP.issubset(body.keys()) and body.get("kind") == "customsearch#search"
        item_ok = bool(items) and all(REQUIRED_ITEM.issubset(it.keys()) for it in items)
        if top_ok and item_ok:
            parity_ok += 1
        print(f"[{dt:6.1f} ms] items={len(items):2d} parity={'OK' if (top_ok and item_ok) else 'FAIL'} | {q}")

    print(
        f"\nSummary: {parity_ok}/{len(QUERIES)} full Google CSE JSON parity | "
        f"p50={statistics.median(latencies_ms):.1f} ms | "
        f"min={min(latencies_ms):.1f} ms | max={max(latencies_ms):.1f} ms"
    )


if __name__ == "__main__":
    main()
