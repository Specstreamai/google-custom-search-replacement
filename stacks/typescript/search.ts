type Source = { title: string; url: string; site: string; snippet: string };

export async function search(q: string): Promise<Source[]> {
  const url = new URL("https://api.specstream.ai/v1/web-search");
  url.searchParams.set("q", q);
  url.searchParams.set("num", "10");
  url.searchParams.set("speed", "fast");

  const res = await fetch(url, {
    headers: { Authorization: "Bearer " + process.env.SPECSTREAM_API_KEY },
  });
  if (!res.ok) throw new Error("SpecStream search: " + res.status);
  const body = (await res.json()) as { data: { sources: Source[] } };
  return body.data.sources;
}
