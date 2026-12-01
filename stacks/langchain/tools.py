import os

import requests
from langchain_core.tools import tool


@tool
def web_search(query: str) -> str:
    """Search the live web. Returns the top results with their source URLs."""
    res = requests.get(
        "https://api.specstream.ai/v1/web-search",
        headers={"Authorization": "Bearer " + os.environ["SPECSTREAM_API_KEY"]},
        params={"q": query, "num": 10, "speed": "fast"},
        timeout=30,
    )
    res.raise_for_status()
    sources = res.json()["data"]["sources"]
    return "\n".join(s["title"] + " (" + s["url"] + "): " + s["snippet"] for s in sources)
