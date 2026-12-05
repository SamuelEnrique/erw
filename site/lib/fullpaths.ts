// Energy Research Warehouse (ERW) site, chain 800, session 13012 (Samuel's word of 5 December 2026, items G1 and P8: "decide
// reviewer status on the server so no battery or held-grid data is in the page payload a reviewer receives, not only
// hidden from view"; "no repository link in a reviewer's view"). No imports: the proxy reads this file as it is.
//
// THE DESIGN, and why.
//   While every page but the four demos is in review, two kinds of browser read a reviewer's pages: a reviewer's (the
//   reviewer cookie, lib/reviewer.ts) and the internal view's (the internal cookie, lib/release.ts). The server now
//   builds the reviewer's page, the narrowest, as THE page, and the internal view's fuller page is a second build of
//   the same page that only the internal cookie reaches. Nothing fuller is ever handed to a reviewer's browser to hide.
//   1. A page drawn once and cached (/data, /terms, /data/methods/<note>, /grid/caiso/alerts) is built without what only
//      the internal view reads: the repository's links and addresses (lib/repolinks.ts). It stays static: one build,
//      cached, read by every reviewer, as before. Its fuller form lives at FULL_VIEW_ROOT + the page's path
//      (app/internal/full/[...path]/page.tsx), drawn on each request after the page itself checks the internal cookie
//      (lib/internalview.ts), and the proxy (proxy.ts) rewrites a request holding a valid internal cookie there. The
//      address in the browser stays the page's own.
//   2. A page drawn on each request already (/grid, /cost-of-power, /research, /ask, /thesis: they read their query or
//      the cookie) asks the request itself (lib/internalview.ts internalRequest, as /grid and /research have since
//      sessions 12213 and 12410), at no cost to its cache.
//   Why not the other ways:
//   - A rewrite of the REVIEWER's request to a variant would make the fuller page the default one: the page a host
//     serves from its cache, at a transport address the proxy may read otherwise (<page>.rsc, <page>.segments/...:
//     Vercel serves both, next start answers 404 there and so cannot test them), would be the fuller page. Here the
//     default is the narrow page: a transport address, a cache, a failed rewrite or a new address all fall back to what
//     a reviewer may read, and the worst case is the internal view seeing the reviewer's page.
//   - Reading the cookie on every page would make the static pages dynamic: each reviewer's read of /data (900 KB) or a
//     method note drawn anew, and a database read failing at that moment failing the page, where today the last good
//     page is served (session 90). Session 12410 kept /data static for that reason (app/data/page.tsx).
//   - Hiding in the browser (components/Reviewer.tsx, ReviewerSafe.tsx) leaves what is hidden in the payload: G1's fault.
//   The test: site/scripts/check-reviewer-payload.mjs (tests/test_session13010_reviewer_payload.py).

/** Where the internal view's form of a cached page is drawn. Under /internal, so the proxy never runs on it, the headers of
 *  next.config.ts (no store, no index, no referrer) apply, and the page checks the internal cookie itself. */
export const FULL_VIEW_ROOT = "/internal/full";

/** The cached pages a reviewer may open whose internal view carries more (the repository's links). Chain 800, session
 *  13062 (the laptop's audit rows LA29 and LA48, "batteries are out"): and two files the Grid tool fetches, made once
 *  when the site is built, whose reviewer's form leaves the storage figures out (lib/withoutstorage.ts): a balancing
 *  authority's facts (/grid/authority/<code>) and a Network view story (/grid/story/<event>). Their internal view's
 *  forms are route handlers under FULL_VIEW_ROOT (app/internal/full/grid/authority, app/internal/full/grid/story).
 *  Chain 800, session 13124 (the laptop's audit row LA86): and the price map's file (/grid/prices-map), whose reviewer's
 *  form leaves out the held grids' price points and their tables' names (lib/heldnodes.ts heldPricesOut); its internal
 *  view's form is app/internal/full/grid/prices-map. */
export const FULL_VIEW_PAGES: readonly RegExp[] = [/^\/data$/, /^\/terms$/, /^\/grid\/caiso\/alerts$/, /^\/data\/methods\/[A-Za-z0-9_-]+$/,
  /^\/grid\/authority\/[A-Za-z0-9_-]+$/, /^\/grid\/story\/[a-z0-9_]+$/, /^\/grid\/prices-map$/];

/** The internal view's address of a page, or null when the page has no second form. A plain page path only: no file
 *  extension (a transport address keeps the page's own, narrow, answer), no escape. */
export function fullViewOf(path: string): string | null {
  const p = path.replace(/\/+$/, "") || "/";
  return FULL_VIEW_PAGES.some((re) => re.test(p)) ? `${FULL_VIEW_ROOT}${p}` : null;
}
