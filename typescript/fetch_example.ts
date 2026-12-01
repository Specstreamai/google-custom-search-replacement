// Drop-in TypeScript/Node fetch client replacing https://www.googleapis.com/customsearch/v1

export interface CustomSearchItem {
  kind: "customsearch#result";
  title: string;
  htmlTitle: string;
  link: string;
  displayLink: string;
  snippet: string;
  htmlSnippet: string;
  pagemap?: Record<string, unknown>;
}

export interface CustomSearchResponse {
  kind: "customsearch#search";
  searchInformation: {
    searchTime: number;
    formattedSearchTime: string;
    totalResults: string;
    formattedTotalResults: string;
  };
  items?: CustomSearchItem[];
}

export async function searchCustom(
  query: string,
  options: { num?: number; start?: number; dateRestrict?: string; siteSearch?: string } = {}
): Promise<CustomSearchResponse> {
  const apiKey = process.env.SPECSTREAM_API_KEY ?? "";
  if (!apiKey) throw new Error("Set SPECSTREAM_API_KEY");

  const url = new URL("https://api.specstream.ai/customsearch/v1");
  url.searchParams.set("q", query);
  if (options.num) url.searchParams.set("num", String(options.num));
  if (options.start) url.searchParams.set("start", String(options.start));
  if (options.dateRestrict) url.searchParams.set("dateRestrict", options.dateRestrict);
  if (options.siteSearch) url.searchParams.set("siteSearch", options.siteSearch);

  const res = await fetch(url, {
    headers: { "X-Goog-Api-Key": apiKey },
  });
  if (!res.ok) {
    throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  }
  return (await res.json()) as CustomSearchResponse;
}

if (require.main === module) {
  searchCustom("Google Custom Search JSON API retirement", { num: 5 }).then((data) => {
    for (const item of data.items ?? []) {
      console.log(`${item.title} -> ${item.link}`);
    }
  });
}
