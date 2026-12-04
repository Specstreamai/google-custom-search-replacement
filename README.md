# Google Custom Search JSON API replacement

Google's Custom Search JSON API shuts down on January 1, 2027. This repository has drop-in code for each stack that moves it to SpecStream with one changed address, and the reply keeps Google's JSON, so the code that reads `items` runs as it is.

## Pricing

| | Google Custom Search JSON API | SpecStream |
| --- | --- | --- |
| Web search | $5 per 1,000 queries, after 100 free a day | $1 per 1,000 fast searches, 80% lower |
| Page extracts | Not offered | $0.80 per 1,000 pages. A page with no text is not charged. |
| Free to start | 100 queries a day | $2 of credit on sign-up, no card. That is 2,000 fast searches. |

- The fast tier is the `$1` price. On `/customsearch/v1`, add `specstream_speed=fast` to the request. On `/v1/web-search`, add `speed=fast`.
- Hosted MCP server: `https://api.specstream.ai/mcp`
- Pay per call with x402 on Base at $2 per 1,000 fast searches: `https://specstream.ai/.well-known/x402`
- Get a key: https://specstream.ai/signup

## Start here

- Interactive migrator: https://specstream.ai/tools/google-cse-migrator
- Command line migrator: `pip install google-cse-migrator` ([PyPI](https://pypi.org/project/google-cse-migrator/)) or `npx @specstream/google-cse-migrator .` ([npm](https://www.npmjs.com/package/@specstream/google-cse-migrator))
- Token tax calculator: https://specstream.ai/tools/token-tax-calculator
- $49 once for 80,000 fast searches that never expire: https://specstream.ai/deals
- Comparison with other search APIs: https://specstream.ai/vs
- [Benchmarks](https://specstream.ai/benchmarks): #1 on WideSearch and 99 on SimpleQA Verified
- Migration report: https://specstream.ai/blog/google-custom-search-json-api-retirement-2027-migration-benchmark

## The one-line change

Replace `https://www.googleapis.com` with `https://api.specstream.ai`, send your SpecStream key as `key=`, and add `specstream_speed=fast` for the fast tier.

```bash
curl -G "https://api.specstream.ai/customsearch/v1" \
  --data-urlencode "key=$SPECSTREAM_API_KEY" \
  --data-urlencode "specstream_speed=fast" \
  --data-urlencode "q=EU DORA subprocessor reporting rules" \
  --data-urlencode "num=10"
```

## Migration guides and examples, by stack

Each row links the live guide and the example in this repository. The example is the same code the guide shows.

| Stack | Guide | Example |
| --- | --- | --- |
| Python | [migrate/google-cse/python](https://specstream.ai/migrate/google-cse/python) | `stacks/python/search.py` |
| TypeScript | [migrate/google-cse/typescript](https://specstream.ai/migrate/google-cse/typescript) | `stacks/typescript/search.ts` |
| Node.js | [migrate/google-cse/nodejs](https://specstream.ai/migrate/google-cse/nodejs) | `stacks/nodejs/search.mjs` |
| Go | [migrate/google-cse/go](https://specstream.ai/migrate/google-cse/go) | `stacks/go/main.go` |
| PHP | [migrate/google-cse/php](https://specstream.ai/migrate/google-cse/php) | `stacks/php/search.php` |
| Ruby | [migrate/google-cse/ruby](https://specstream.ai/migrate/google-cse/ruby) | `stacks/ruby/search.rb` |
| Java | [migrate/google-cse/java](https://specstream.ai/migrate/google-cse/java) | `stacks/java/Search.java` |
| C# | [migrate/google-cse/csharp](https://specstream.ai/migrate/google-cse/csharp) | `stacks/csharp/Program.cs` |
| curl | [migrate/google-cse/curl](https://specstream.ai/migrate/google-cse/curl) | `stacks/curl/search.sh` |
| LangChain | [migrate/google-cse/langchain](https://specstream.ai/migrate/google-cse/langchain) | `stacks/langchain/tools.py` |
| LlamaIndex | [migrate/google-cse/llamaindex](https://specstream.ai/migrate/google-cse/llamaindex) | `stacks/llamaindex/tools.py` |
| Vercel AI SDK | [migrate/google-cse/vercel-ai-sdk](https://specstream.ai/migrate/google-cse/vercel-ai-sdk) | `stacks/vercel-ai-sdk/tools/web-search.ts` |
| OpenAI Agents SDK | [migrate/google-cse/openai-agents](https://specstream.ai/migrate/google-cse/openai-agents) | `stacks/openai-agents/agent.py` |
| n8n | [migrate/google-cse/n8n](https://specstream.ai/migrate/google-cse/n8n) | `stacks/n8n/n8n-workflow.json` (import it into n8n) |
| Cloudflare Workers | [migrate/google-cse/cloudflare-workers](https://specstream.ai/migrate/google-cse/cloudflare-workers) | `stacks/cloudflare-workers/src/index.ts` |

## Other examples in this repository

- `curl/examples.sh`: web search, site-restricted search, date filter, `fields` mask, and `searchType=image`
- `python/requests_example.py`: a `requests` drop-in
- `python/langchain_example.py`: the LangChain `GoogleSearchAPIWrapper` replacement
- `python/google_api_client_example.py`: `google-api-python-client` pointed at SpecStream
- `typescript/fetch_example.ts`: a Node.js, Edge or browser `fetch` drop-in
- `typescript/googleapis_example.ts`: the `googleapis` customsearch client
- `go/main.go`: a `net/http` drop-in with strict `pagemap` decoding
- `benchmark/cse_parity_bench.py`: a JSON schema parity and latency runner for both APIs

## Get an API key

Sign up at https://specstream.ai/signup. The $2 of free credit needs no card and covers 2,000 fast searches.

## Related data and plans

* Side by side: [SerpApi alternative](https://specstream.ai/alternatives/serpapi), [Exa alternative](https://specstream.ai/alternatives/exa), [Tavily alternative](https://specstream.ai/alternatives/tavily), [Firecrawl alternative](https://specstream.ai/alternatives/firecrawl)
* Open samples with DOIs: [SpecStream tools](https://zenodo.org/records/23904369) and [Open Web Authority 100K](https://zenodo.org/records/24798026)
* API reference, quickstarts and the MCP server: [specstream.ai/docs](https://specstream.ai/docs)
* Every request ready to run in Postman: [SpecStream API collection](https://www.postman.com/specstream-9463290/specstream/collection/b1o0cmn/specstream-api)
* Ready datasets searched in plain words: [dataset finder](https://specstream.ai/tools/dataset-finder)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT
