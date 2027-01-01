// Session 67: the release gate. One list: every page of the site and its status. A tool is open to visitors only once
// Samuel has approved it. To open or lock a tool, change its one line here. The tests hold this list to tests/open_pages.py (session 30079).
//
//   live    open to every visitor
//   review  listed in the menu, greyed and not clickable; its address answers the short "in review" page
//
// A path takes the status of the longest entry that is the path itself or a parent of it ("/grid/ercot" reads
// "/grid/ercot", else "/grid"); "/" matches only itself. A path with no entry is in review. This is a curtain for
// visitors, not security: the API routes and the data are as they were (docs/release-gate.md). The internal view
// (/internal/unlock?token=<INTERNAL_COSTS_TOKEN>) opens everything. No imports: the proxy, the pages, the menu and
// scripts/check-routes.mjs all read this file as it is.
// Session 177: the internal view also opens from a form, /internal/open, which sends the token in the request's body
// (no token in an address); the link above works as it did. The internal pages (/internal/costs, /internal/ask,
// /internal/usage, /internal/open) have no line below: every /internal address is exempt from the curtain and checks
// the token or the internal cookie itself.

export type Status = "live" | "review";

export const RELEASE: Record<string, Status> = {
  // Session 126 (the owner's instruction, 5 October 2026): the home page, About, Terms, the seller's tab and the four
  // methods notes are in review. Three pages stayed open then: /cost-of-power/battery, /network and /storage. Since
  // session 166 (8 October 2026) those three are in review too: no page is live.
  "/": "review",
  "/cost-of-power/battery": "review",  // session 166 (the owner's instruction of 8 October 2026): no page is live
  "/cost-of-power/battery/awards": "review",  // session 115: what Texas's storage resources were awarded day-ahead; without its own line it would take the live battery page's status
  "/cost-of-power/seller": "review",
  // session 145: /cost-of-power/seller/v2 is retired and redirects to /cost-of-power/seller (next.config.ts); its line stays so that an address typed by hand never reads as a page with no status
  "/cost-of-power/seller/v2": "review",  // session 107: version 2 of the seller's tab; without its own line it would take the live tab's status
  "/network": "review",  // session 166: in review
  // session 168: version 3 is the network page now, at /network; /network/v3 is retired and redirects to it (next.config.ts); its line stays so that an address typed by hand never reads as a page with no status
  "/network/v3": "review",  // session 93: version 3 (replay, a shareable address, prices, trace)
  "/storage": "review",  // session 166: in review
  // session 239: six pages hold what thirteen held, each as tabs of one address (lib/tabs.ts). /storage/buildout,
  // /storage/owners, /severance/lease, /explorer/ercot-peak-premium, /consumption, /deals/v2, /companies and /resources
  // redirect to the tab each became (next.config.ts); their lines stay so that an address typed by hand never reads as
  // a page with no status, and so that what answers under them (/resources/layer, /resources/overlay,
  // /severance/lease/real) keeps the status it had. Every surviving page is in review, as each folded page was.
  "/storage/buildout": "review",
  "/battery/customer": "review",  // session 88: what a battery saves a customer; the reader's own numbers, in the browser
  "/storage/owners": "review",  // session 87: without its own line it would take /storage's status
  "/contracts": "review",  // session 83: an internal table; it stays behind the internal view
  "/shoulder": "review",  // session 75  // session 72: without its own line it would take /storage's status
  "/about": "review",
  "/terms": "review",
  "/privacy": "review",  // session 177: what the site records and what it does not (usage counts, cookies, storage)
  "/start": "review",  // session 12202 (chain 800, part E): the start page, where a reviewer link lands (lib/reviewer.ts); not in the menu
  // the methods pages the live tools link to
  "/data/methods/battery_stack": "review",
  "/data/methods/battery_earns_algorithm": "review",  // session 178: every number of the battery page, step by step
  "/data/methods/cost_of_power": "review",
  "/data/methods/generator_earns_algorithm": "review",  // session 183: every number of the seller page, step by step
  "/data/methods/datacenter_pays_algorithm": "review",  // session 190: every number of "What a datacenter pays", step by step
  "/data/methods/grid_network": "review",
  "/data/methods/storage": "review",

  "/board": "review",
  // session 132: /board/v4, /board/v3 and /markets are retired and redirect to /board (next.config.ts); their lines stay so that an address typed by hand never reads as a page with no status
  "/board/v4": "review",  // session 127: the price board, version 4 (every price held: latest, moves over a day, week, month and year, its one-year range; the spreads; what is not held)
  "/board/v3": "review",  // session 104: the price board, version 3 (power by grid, gas, oil; last value, day, week, thirty days)
  "/markets": "review",
  "/cost-of-power": "review",
  "/supply": "review",  // session 134: supply and trade (storage, stocks, production, refining, trade and positioning against last week, last year and the five-year average)
  "/prices": "review",
  "/explorer/ercot-peak-premium": "review",
  // session 403: the signature explorers (platform tool 5), each at /explore/<name>, in review and not in the menu (lib/pages.ts)
  "/explore/ercot-peak-premium": "review",  // session 403: the thesis chart live, by hub, year and month (the ERCOT tab of /prices is the older view)
  "/grid": "review",
  "/mix": "review",
  "/prices/compare": "review",  // session 96: where power is cheap (hub and zone prices compared)
  "/demand": "review",  // session 97: the demand growth explorer; session 152: one page, two views (as metered, and with the weather taken out)
  // session 152: /demand/weather (sessions 126 and 129, never on main as a page) is the second view of /demand and redirects to it (next.config.ts); its line stays so that an address typed by hand never reads as a page with no status
  "/explore/demand-growth": "review",  // session 404: the second signature explorer (platform tool 5), growth since 2019 by grid and by window, not in the menu (lib/pages.ts)
  "/demand/weather": "review",  // session 126: demand growth with the weather taken out (NOAA station temperatures)
  // session 144: /curtailment/v2 is retired and redirects to /curtailment (next.config.ts); its line stays so that an address typed by hand never reads as a page with no status
  "/curtailment/v2": "review",  // session 98: curtailment, version 2 (California by hour, month and reason, against battery charging)
  "/queues": "review",  // session 95: the interconnection queue explorer
  "/explore/interconnection": "review",  // session 405: the third signature explorer, the six ISO queues by entry year and status (iso_queue_statistics)
  // session 133: /mix/v2, /mix/clean and /mix/stress are retired and redirect to /mix (next.config.ts); their lines stay so that an address typed by hand never reads as a page with no status
  "/mix/clean": "review",  // session 122: how clean each grid's generation is, and when (hourly against annual matching, the cleanest hours, load moved into them)
  "/mix/stress": "review",  // session 123: how hard each grid works (evening ramp, lowest net load, fuels in the tightest hours, dark and calm stretches)
  "/mix/v2": "review",  // session 94: the energy mix, version 2 (any grid, any month or year, two grids side by side, the records)
  "/curtailment": "review",  // session 144: the one curtailment page (every grid by day and month, California by the hour, where free energy is, what it is worth)
  "/emissions": "review",
  "/consumption": "review",
  "/grid/ercot": "review",
  "/grid/caiso": "review",
  "/grid/pjm": "review",
  "/grid/nyiso": "review",
  "/grid/isone": "review",
  "/grid/miso": "review",
  "/grid/spp": "review",
  "/map": "review",  // session 167: the one project map (version 2's layout and data with version 1's card, state filter, kinds, table by technology and Reset)
  "/resources": "review",  // session 146: where the resources are (the natural resource layers on one map, with the plants, the queue and the datacenters over them); its layer files are read through /resources/layer and /resources/overlay, which take this line's status
  "/map/v2": "review",  // session 105: the project map, version 2 (EIA-860M's operating and planned units, with the queue beside it); since session 167 it redirects to /map
  "/datacenters": "review",
  // session 241: /datacenters/v2 is retired and redirects to /datacenters, which draws its blocks (next.config.ts); its line stays so that an address typed by hand never reads as a page with no status
  "/datacenters/v2": "review",  // session 106: the tracker, version 2 (ERCOT's large-load status beside the facilities held)
  "/companies": "review",
  "/thesis": "review",  // session 135: Thesis Builder (a niche typed, a run queued, the report in tabs, the PitchBook stage); internal, and the page checks the internal cookie itself
  "/policy": "review",
  "/deals": "review",
  "/deals/v2": "review",  // session 113: the deals tracker, version 2 (the battery page's layout; the deals already extracted, duplicates shown once)
  "/events": "review",
  "/tour": "review",
  "/learn/problems": "review",
  "/learn/bill": "review",
  "/play/battery": "review",
  "/play/ev": "review",  // session 294: the EV game (in review, as every page)
  "/severance": "review",
  "/impact": "review",  // session 347: what a project does for a state (tool 17), NLR's JEDI models and the tax rules held
  "/severance/lease": "review",
  "/digest": "review",
  "/roundup": "review",
  "/subscribe": "review",
  "/data": "review",
  "/data/standard": "review",
  "/data/licenses": "review",  // session 30082: its own line, so that it stays shut when /data opens (the launch audit: a working log, not a page)
  "/data/methods": "review",
  "/data/faults": "review",  // session 103: known faults in source data
  // session 238: Automated Analysis is Research, at /research; /analysis and the addresses under it are retired and redirect there (next.config.ts); its line stays so that an address typed by hand never reads as a page with no status
  "/analysis": "review",
  "/research": "review",
  // session 30080: two cards whose figures hold the Texas commission's transmission charge; each has its own line so that it stays shut when /research opens
  "/research/card/siting_gigawatt": "review",
  "/research/card/siting_flexible": "review",
  "/ask": "review",
  "/ask/ercot": "review",  // session 92: Ask ERCOT, the reference version
  "/reports": "review",
  "/home/v2": "review",  // session 110: the home page and menu by audience, a draft
  // chain 1011 (session 49200, Samuel's word of 30 December 2026): the three designs of chain 1001, to click through on the live site.
  // In review: the internal view opens them, no visitor does, and no menu or site map names them. They replace nothing: "/", "/grid"
  // and "/board" are the pages they were. Every other address under /design (chain 985's designs) has no line, so it is in review too;
  // "/design" itself is no page and has no line, because the checks open every address listed here (scripts/check-csp.mjs).
  "/design/front": "review",
  "/design/grid": "review",
  "/design/board": "review",
  // chain 1017 (session 49600, 1 January 2027): the new home page as a preview (the roadmap of 31 December, version A's first screen
  // with B's cards). In review, in no menu, not indexed; it replaces nothing: "/" is the page it was.
  "/design/home": "review",
  // session 11808 (the owner's instruction of 30 November 2026): these four, and no other page, are open to visitors
  "/demos": "live",
  "/demos/battery": "live",
  "/demos/network": "live",
  "/demos/datacenter": "live",
};
/** An open page that opens nothing under it: an address under /demos that is not one of its own three is in review. */
const ONLY_ITSELF = ["/demos", "/demos/battery", "/demos/network", "/demos/datacenter"];

/** Never behind the curtain: the API and route handlers (the scheduled jobs and the game read them), the internal
 * routes (each has its own token), the in-review page itself, Next's own files and anything with a file extension. */
export function exempt(path: string): boolean {
  return path.startsWith("/api/") || path.startsWith("/internal/") || path.startsWith("/_next/") || path === "/in-review"
    || path === "/severance/finder/download" || /\.[a-z0-9]+$/i.test(path);
}

/** The status of a path (no query, no hash). */
export function statusOf(path: string): Status {
  let p = path.split(/[?#]/)[0].replace(/\/+$/, "") || "/";
  try { p = decodeURIComponent(p); } catch { /* a malformed escape stays as it is */ }
  if (exempt(p)) return "live";
  p = p.replace(/^\/demos\/media\/([a-z]+)$/, "/demos/$1");  // a film has its page's status (app/demos/media/[id]/route.ts)
  const asked = p;
  for (;;) {
    if (p in RELEASE && (p === asked || !ONLY_ITSELF.includes(p))) return RELEASE[p];
    const i = p.lastIndexOf("/");
    if (i <= 0) return "review";  // "/" is not a parent: only the home page itself is "/"
    p = p.slice(0, i);
  }
}
export const isLive = (path: string) => statusOf(path) === "live";
/** An href as the site writes it: a site path is gated, anything else (another site, mailto, a bare hash) is not. */
export const gated = (href: string) => href.startsWith("/") && !href.startsWith("//") && statusOf(href) === "review";

// The internal view: two cookies set by /internal/unlock, both for 90 days. COOKIE is httpOnly and holds a digest of
// the token (never the token); the proxy opens the review pages only when it matches. VIEW is readable by the page's
// own script and only tells the menu to draw itself as the internal view; it opens nothing.
export const COOKIE = "erw_internal";
export const VIEW = "erw_view";
export const MAX_AGE = 90 * 24 * 3600;
export async function digest(token: string): Promise<string> {
  const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(`erw-internal-view:${token}`));
  return [...new Uint8Array(d)].map((b) => b.toString(16).padStart(2, "0")).join("");
}
/** Session 371 (docs/security.md, S1): does a cookie hold the digest of the token? Compared in constant time, as
 * internalOk (lib/thesis/server.ts) and the form's door (sameSecret, lib/guard.ts) compare; the proxy and the battery
 * page compared with ===. No import, so the proxy can use it. */
export async function cookieOpens(have: string | undefined, token: string | undefined): Promise<boolean> {
  if (!token || !have) return false;
  const want = await digest(token);
  if (have.length !== want.length) return false;
  let d = 0;
  for (let i = 0; i < want.length; i += 1) d |= have.charCodeAt(i) ^ want.charCodeAt(i);
  return d === 0;
}

/** Session 30064 (row C990-4 of the launch audit): a page's metadata, with its tag that asks search engines to stay away only while
 *  the page is not open: 22 pages carried it in their own file, so a page opened by its line above alone would still have sent them
 *  away. The page a visitor meets in review (/in-review) carries its own tag. The four demo pages, open since 30 November, follow
 *  their lines too since session 30075 (the owner's yes of 22 December 2026 to a site map that names the open pages). */
export function untilLive<T extends { robots?: unknown }>(path: string, meta: T): T {
  if (statusOf(path) !== "live") return meta;
  const open = { ...meta };
  delete open.robots;
  return open;
}
