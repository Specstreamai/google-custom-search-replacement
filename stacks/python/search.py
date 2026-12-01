import os

import requests

res = requests.get(
    "https://api.specstream.ai/v1/web-search",
    headers={"Authorization": "Bearer " + os.environ["SPECSTREAM_API_KEY"]},
    params={"q": "open source vector databases", "num": 10, "speed": "fast"},
    timeout=30,
)
res.raise_for_status()
for source in res.json()["data"]["sources"]:
    print(source["title"], source["url"], source["snippet"])
