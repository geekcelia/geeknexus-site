export default {
  async fetch(request, env) {
    if (request.method !== "GET" && request.method !== "HEAD") {
      return new Response(null, {status: 405, headers: {Allow: "GET, HEAD"}});
    }

    const url = new URL(request.url);
    const isHome = url.pathname === "/shop" || url.pathname === "/shop/";
    const isAsset = /^\/shop\/assets\/[a-z0-9]+\.[a-f0-9]{12}\.(css|webp)$/.test(url.pathname);
    if (!isHome && !isAsset) return new Response(null, {status: 404});

    url.pathname = isHome ? "/index.html" : url.pathname.slice("/shop".length);
    url.search = "";
    const asset = await env.ASSETS.fetch(new Request(url, {method: request.method}));
    const response = new Response(asset.body, asset);
    if (response.ok) {
      response.headers.set("Cache-Control", isHome ? "public, max-age=300" : "public, max-age=31536000, immutable");
    }
    response.headers.set("X-Content-Type-Options", "nosniff");
    response.headers.set("Referrer-Policy", "no-referrer");
    return response;
  }
};
