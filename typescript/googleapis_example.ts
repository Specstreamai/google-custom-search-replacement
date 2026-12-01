// Migrating googleapis customsearch v1 to SpecStream /customsearch/v1
// Replace base endpoint by routing calls to https://api.specstream.ai/customsearch/v1

export async function listCustomSearch(params: {
  q: string;
  num?: number;
  start?: number;
  cx?: string;
  dateRestrict?: string;
  siteSearch?: string;
  fields?: string;
}) {
  const apiKey = process.env.SPECSTREAM_API_KEY ?? "";
  if (!apiKey) throw new Error("Set SPECSTREAM_API_KEY");
  const url = new URL("https://api.specstream.ai/customsearch/v1");
  for (const [k, v] of Object.entries(params)) {
    if (v !== undefined) url.searchParams.set(k, String(v));
  }
  const res = await fetch(url, { headers: { "X-Goog-Api-Key": apiKey } });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json();
}
