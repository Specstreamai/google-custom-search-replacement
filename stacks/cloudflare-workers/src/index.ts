type Env = { SPECSTREAM_API_KEY: string };

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    const q = new URL(request.url).searchParams.get("q") ?? "";

    const url = new URL("https://api.specstream.ai/v1/web-search");
    url.searchParams.set("q", q);
    url.searchParams.set("num", "10");
    url.searchParams.set("speed", "fast");

    const res = await fetch(url, {
      headers: { Authorization: "Bearer " + env.SPECSTREAM_API_KEY },
    });
    const body = (await res.json()) as { data: { sources: unknown[] } };
    return Response.json(body.data.sources);
  },
};
