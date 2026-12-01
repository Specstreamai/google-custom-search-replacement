#!/usr/bin/env bash
set -euo pipefail

: "${SPECSTREAM_API_KEY:?Set SPECSTREAM_API_KEY first (get $2 free credit at https://specstream.ai/workspace)}"

echo "=== 1. Standard web search ==="
curl -sS -G "https://api.specstream.ai/customsearch/v1" \
  --data-urlencode "key=$SPECSTREAM_API_KEY" \
  --data-urlencode "q=PostgreSQL 18 release notes" \
  --data-urlencode "num=5" | head -c 600
echo -e "\n"

echo "=== 2. Site-restricted + dateRestrict + fields partial response mask ==="
curl -sS -G "https://api.specstream.ai/customsearch/v1/siterestrict" \
  -H "X-Goog-Api-Key: $SPECSTREAM_API_KEY" \
  --data-urlencode "q=subprocessor list" \
  --data-urlencode "siteSearch=anthropic.com" \
  --data-urlencode "dateRestrict=y1" \
  --data-urlencode "fields=items(title,link,displayLink),searchInformation/totalResults" | head -c 600
echo -e "\n"

echo "=== 3. Image search (searchType=image) ==="
curl -sS -G "https://api.specstream.ai/customsearch/v1" \
  -H "Authorization: Bearer $SPECSTREAM_API_KEY" \
  --data-urlencode "q=Frankfurt skyline" \
  --data-urlencode "searchType=image" \
  --data-urlencode "imgSize=large" \
  --data-urlencode "num=3" | head -c 600
echo
