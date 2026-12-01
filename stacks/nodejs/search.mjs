const url = new URL("https://api.specstream.ai/v1/web-search");
url.searchParams.set("q", "open source vector databases");
url.searchParams.set("num", "10");
url.searchParams.set("speed", "fast");

const res = await fetch(url, {
  headers: { Authorization: "Bearer " + process.env.SPECSTREAM_API_KEY },
});
if (!res.ok) throw new Error("SpecStream search: " + res.status);
const { data } = await res.json();
for (const source of data.sources) console.log(source.title, source.url, source.snippet);
