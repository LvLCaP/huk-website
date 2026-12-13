// hukinteractive.io is being retired (expires 2027-02-09); hukinteractive.com is the main domain.
// Every request on the old domain gets a 301 to the same path and query on .com,
// except ads.txt / app-ads.txt, which AdMob crawls on the developer domain of each
// store listing: those keep answering 200 on .io until every listing points to .com.
const OLD_HOSTS = new Set(["hukinteractive.io", "www.hukinteractive.io"]);
const NEW_HOST = "hukinteractive.com";
const SERVE_ON_OLD_HOST = new Set(["/ads.txt", "/app-ads.txt"]);

export async function onRequest(context) {
  const url = new URL(context.request.url);
  // www.hukinteractive.com is attached to this Pages project only to redirect to the apex.
  // hukinteractive.pages.dev (production alias) would be a crawlable duplicate of the site;
  // preview hashes like abc123.hukinteractive.pages.dev already get X-Robots-Tag: noindex.
  if (url.hostname === "www." + NEW_HOST || url.hostname === "hukinteractive.pages.dev") {
    url.protocol = "https:";
    url.hostname = NEW_HOST;
    url.port = "";
    return new Response(null, {
      status: 301,
      headers: { Location: url.toString(), "Cache-Control": "public, max-age=3600" },
    });
  }
  if (OLD_HOSTS.has(url.hostname) && !SERVE_ON_OLD_HOST.has(url.pathname)) {
    url.protocol = "https:";
    url.hostname = NEW_HOST;
    url.port = "";
    return new Response(null, {
      status: 301,
      headers: { Location: url.toString(), "Cache-Control": "public, max-age=3600" },
    });
  }
  return context.next();
}
