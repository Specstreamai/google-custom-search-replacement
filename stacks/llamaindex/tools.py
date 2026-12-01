import os

import requests
from llama_index.core.tools import FunctionTool


def web_search(query: str) -> list[dict]:
    """Search the live web. Returns title, url and snippet for each result."""
    res = requests.get(
        "https://api.specstream.ai/v1/web-search",
        headers={"Authorization": "Bearer " + os.environ["SPECSTREAM_API_KEY"]},
        params={"q": query, "num": 10, "speed": "fast"},
        timeout=30,
    )
    res.raise_for_status()
    return [
        {"title": s["title"], "url": s["url"], "snippet": s["snippet"]}
        for s in res.json()["data"]["sources"]
    ]


tools = [FunctionTool.from_defaults(fn=web_search)]
