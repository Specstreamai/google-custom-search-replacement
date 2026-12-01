import { tool } from "ai";
import { z } from "zod";

export const webSearch = tool({
  description: "Search the live web. Returns results with their source URLs.",
  inputSchema: z.object({ query: z.string() }),
  execute: async ({ query }) => {
    const url = new URL("https://api.specstream.ai/v1/web-search");
    url.searchParams.set("q", query);
    url.searchParams.set("num", "10");
    url.searchParams.set("speed", "fast");

    const res = await fetch(url, {
      headers: { Authorization: "Bearer " + process.env.SPECSTREAM_API_KEY },
    });
    const body = await res.json();
    return body.data.sources.map((source: { title: string; url: string; snippet: string }) => ({
      title: source.title,
      url: source.url,
      snippet: source.snippet,
    }));
  },
});
