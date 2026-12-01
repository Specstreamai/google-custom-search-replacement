# Google Custom Search JSON API Replacement (Jan 1, 2027 Cutoff)

Drop-in `/customsearch/v1` and `/customsearch/v1/siterestrict` migration examples and parity benchmark suite for moving off Google Custom Search JSON API before its **January 1, 2027** shutdown.

- **Canonical migration report:** https://specstream.ai/blog/google-custom-search-json-api-retirement-2027-migration-benchmark
- **Interactive converter:** https://specstream.ai/tools/google-cse-migrator
- **Search benchmarks (#1 across 15 public web-search and extraction benchmarks):** https://specstream.ai/benchmarks
- **Raw benchmark traces:** https://huggingface.co/datasets/SpecStreamAI/benchmark-results

## Why teams migrate with one base URL swap

| Capability | Google Custom Search JSON API | SpecStream `/customsearch/v1` |
| --- | --- | --- |
| Status | Shuts down January 1, 2027 (closed to new users) | Live production, EU-sovereign Frankfurt infrastructure |
| Price per 1,000 searches | $5.00 (after 100 free/day) | **$1.00** (fast drop-in tier; $5.00 default answer tier) |
| Daily query cap | Hard 10,000 queries/day | **No daily cap** |
| Programmable Search Engine (`cx`) | Required in Google Console | Accepted and echoed; **zero console config required** |
| Parameter & JSON parity | Native | `q`, `num`, `start` (incl. `start=0`), `siteSearch`, `siteSearchFilter`, `exactTerms`, `excludeTerms`, `orTerms`, `hq`, `fileType`, `dateRestrict`, `lowRange`, `highRange`, `lr`, `hl`, `cr`, `gl`, `safe`, `sort=date`, `searchType=image` + image filters, `fields` partial response mask, `prettyPrint`, `pagemap`, `google.rpc.Code` errors |
| Free starting credit | Closed to new accounts | **$2 free credit on sign-up** (2,000 drop-in searches, no card) |

## Quick start (1-line host swap)

Replace `https://www.googleapis.com` (or `https://customsearch.googleapis.com`) with `https://api.specstream.ai` and pass your SpecStream key via `key=`, `X-Goog-Api-Key`, or `Authorization: Bearer`:

```bash
curl -G "https://api.specstream.ai/customsearch/v1" \
  --data-urlencode "key=$SPECSTREAM_API_KEY" \
  --data-urlencode "q=EU DORA subprocessor reporting rules" \
  --data-urlencode "num=10"
```

## Included examples & parity verifier

- `curl/examples.sh` — web search, site-restricted search, date filter, `fields` mask, and `searchType=image`
- `python/requests_example.py` — standard Python `requests` drop-in
- `python/langchain_example.py` — migrating LangChain `GoogleSearchAPIWrapper` (8,368 public GitHub files affected)
- `python/google_api_client_example.py` — pointing `google-api-python-client` at SpecStream
- `typescript/fetch_example.ts` — Node.js / Edge / browser `fetch` drop-in
- `typescript/googleapis_example.ts` — migrating `googleapis` customsearch client
- `go/main.go` — standard `net/http` Go drop-in with strict `pagemap` decoding
- `benchmark/cse_parity_bench.py` — live JSON schema parity & latency benchmark runner

## Get an API key

Sign up at https://specstream.ai/workspace ($2 free credit, no card required, covers 2,000 `/customsearch/v1` searches).

## License

MIT
