// Session 12201 (chain 800, part B): the reviewer link. Samuel lets a named reviewer into the pages listed below and no
// others, without making the site public (docs/release-gate.md, "The reviewer link"). No imports: the proxy, the menu,
// the API route and the node tests all read this file as it is.
//
// How it works:
//   - Samuel makes a token with scripts/reviewer_token.py; the token goes to the reviewer as https://<site>/r/<token>,
//     its digest goes into the environment variable REVIEWER_TOKENS as "reviewer-N:<digest>" (never into the
//     repository). The labels are reviewer-1 to reviewer-8: no names.
//   - /r/<token> sets one httpOnly cookie holding the token's digest (never the token) and goes to /start.
//   - The proxy opens a page to that cookie only when the page is on the list below, the switch is on, the date is
//     not past EXPIRES, and the digest is one of REVIEWER_TOKENS whose label REVIEWER_OFF does not name.
//   - The switch: REVIEWER_LINKS=on. Anything else, or nothing, is off: every /r/ address then answers the in-review
//     page and the cookie opens nothing.
//   - One token is switched off by naming its label in REVIEWER_OFF ("reviewer-3", or "reviewer-3,reviewer-5"); the
//     others go on working.
// A reviewer never sees a battery, storage or game page, whatever the list says (NEVER below; Samuel's ruling of
// 4 December 2026, "batteries are out").

export const REVIEWER_COOKIE = "erw_reviewer";

/** The last moment a reviewer link opens anything (UTC). After it every reviewer is shown the in-review page.
 * Chain 900 (session 21037), Samuel's word of 18 December 2026, 02:42 PST: "We were not selected to SCV. [...] The links
 * that we sent to the review committee should become obsolete (stop working)." Until then the end of 20 December; now
 * the end of 17 December, a moment already past when the change landed, so every link ends with the deploy. */
export const EXPIRES = "2026-12-17T23:59:59Z";

/** Limits other pages enforce for a reviewer (chain 805 enforces them on Thesis Builder and Ask). */
export const THESIS_RUNS_PER_TOKEN = 2;
export const ASK_QUESTIONS_PER_TOKEN_DAY = 20;

export const LABELS = ["reviewer-1", "reviewer-2", "reviewer-3", "reviewer-4", "reviewer-5", "reviewer-6", "reviewer-7", "reviewer-8"] as const;

/** The pages a reviewer may open. `under`: the addresses under it open too (a view written in the query, ?view=,
 * opens with its page in every case). */
export const REVIEWER_PAGES: readonly { path: string; under: boolean }[] = [
  { path: "/start", under: false },          // the start page, where /r/<token> lands
  { path: "/grid", under: true },            // the Grid tool; its views are ?view=; /grid/caiso/alerts is its Flex Alert scorecard
  { path: "/cost-of-power", under: false },  // Datacenters and its All grids view (?view=allgrids); the battery and seller tabs under it are not
  { path: "/ask", under: true },
  { path: "/research", under: true },        // Research, its weeks and its cards
  { path: "/thesis", under: true },
  { path: "/about", under: true },
  { path: "/data", under: false },           // Data and methods
  { path: "/data/methods", under: true },    // session 12206: the method notes (there is no index); a battery or storage note stays shut by NEVER
  { path: "/terms", under: false },
  { path: "/privacy", under: false },
];

/** Never open to a reviewer, whatever the list says: batteries, storage, the games, the seller's tab, the demos, and the
 * grids whose figures are held (PJM stays internal). Session 12410 (chain 805, window 3's hostile read A2): the two
 * build records of Ask, /data/methods/ask and /data/methods/ask_ercot, which name the battery page; /ask links the short
 * note /data/methods/ask_answers. Tested on hrefs as well (GateRestore): a query or a hash after the slug matches too.
 * Chain 800, session 12210 (hostile read M1, M2, M7 and L1, Samuel's word of 4 December 2026), the alternatives at the
 * end: every method note whose name names a held grid (pjm, miso, nyiso, isone, and the codes nyis and isne: 21 notes on
 * 4 December 2026, reserve_quantities_nyiso_spp and miso_pause among them); the notes that carry a held grid's price
 * (datacenter_pays_algorithm, events) or the seller's whole method (generator_earns_algorithm); and every Research week
 * page, /research/<week>, which draws a battery chart and a model's cost (the cards under /research/card stay open). The
 * proxy reads the path after plainPath, so a query, a hash, a closing slash, an escape or other letter case shuts the
 * same page. cost_of_power stays open: it is the Datacenters page's own method. Window 2's read of the same evening: five
 * more open notes print a held grid's own figures (iso_zone_prices_history, iso_dam_hub_prices, iso_trader_daily,
 * capacity_and_ancillary, event_study), and no page a reviewer reaches needs them; shut. Session 12213 (chain 800, the
 * same ruling): problem_sets, the note of the problem sets (/learn/problems, not a reviewer's page), which names the
 * game's battery, the storage set and the seller's model on most of its lines; no page a reviewer reaches needs it.
 * Chain 800, session 13000 (the laptop's audit rows LB11, LB15 and LB16, agreed with window 2 on 5 December 2026, under
 * Samuel's ruling "batteries are out"): twelve notes one link from /data that describe a battery page, table or switch
 * or print a held grid's rows: grid_stress, demand_growth, grid_network_v3, stress_days, trader_view, curtailment,
 * caiso_curtailment_intervals, node_basis, ercot_disclosure_scoping, ercot_dam_esr_awards, ercot_sced_esr_hourly and
 * ercot_rtm_node_prices. No page a reviewer reaches links them by name.
 * Session 30080 (chain 970): the findings cards siting_gigawatt and siting_flexible, whose figures hold the Public Utility
 * Commission of Texas's transmission charge (texas_transmission_matrix), held until its permission or the owner's word.
 * lib/researchhide.ts reads this same list, so Research draws neither for a visitor. */
export const NEVER = /batter|storage|shoulder|\/play(\/|$)|game|seller|\/demos(\/|$)|^\/grid\/(pjm|miso|nyiso|isone)(\/|$)|^\/data\/methods\/ask(_ercot)?([?#/]|$)|^\/data\/methods\/[^/?#]*(pjm|miso|nyis|isne|isone)|^\/data\/methods\/(datacenter_pays_algorithm|events|generator_earns[^/?#]*|iso_zone_prices_history|iso_dam_hub_prices|iso_trader_daily|capacity_and_ancillary|event_study|problem_sets|grid_stress|demand_growth|grid_network_v3|stress_days|trader_view|curtailment|caiso_curtailment_intervals|node_basis|ercot_disclosure_scoping|ercot_dam_esr_awards|ercot_sced_esr_hourly|ercot_rtm_node_prices)([?#/]|$)|^\/research\/(?!card(\/|$))[^/?#]+|siting_(gigawatt|flexible)/i;

/** Session 12205 (chain 800, part E): the same grids named in the address's query (the Grid tool's and the Datacenters
 * page's ?grid=pjm, a list of grids, an area), which the path alone does not show. */
export const HELD_GRID = /^(pjm|miso|nyiso|nyis|isone|isne)$/i;
/** Chain 800, session 13060 (the laptop's audit row LA11, 5 December 2026): the Grid tool also takes its grid from `ba`
 * (the Mix view's select "Grid operator (hourly)" submits it) and from `node` (the Network view's open panel), and
 * lib/gridtool.ts gridBy strips every character that is not a letter or a digit before it chooses, so /grid?ba=pjm,
 * /grid?node=NYIS, /grid?grid=iso-ne and /grid?grid=pjm. opened a held grid's whole tool to a reviewer. Both words are
 * read now, and a word is put to HELD_GRID as gridBy reads it (heldWord). */
export const GRID_KEYS = ["grid", "grids", "area", "iso", "ba", "node"];

/** Does this word name a held grid, read as lib/gridtool.ts gridBy reads it (case and every character that is not a
 * letter or a digit set aside: "ISO-NE", "p-j-m", "pjm.")? */
export function heldWord(word: string): boolean {
  return HELD_GRID.test(word.toLowerCase().replace(/[^a-z0-9]/g, ""));
}

/** May a reviewer open an address with this query? No when any grid it names is one of HELD_GRID. */
export function queryMay(search: string | URLSearchParams): boolean {
  const q = typeof search === "string" ? new URLSearchParams(search.replace(/^\?/, "").split("#")[0]) : search;
  for (const k of GRID_KEYS) for (const v of q.getAll(k)) for (const g of v.split(",")) if (heldWord(g)) return false;
  return true;
}

/** Chain 800, session 13060 (row LA2): a held grid named as a word inside a longer name (a gallery template
 * watch_nyiso_reg, a title "NYISO regulation, day-ahead"), between characters that are not letters. */
export const HELD_GRID_WORD = /(?:^|[^a-z])(?:pjm|miso|nyiso|isone|iso-ne|nyis|isne)(?:[^a-z]|$)/i;

/** A path as the list reads it: no query, no hash, no closing slash, escapes decoded. */
export function plainPath(path: string): string {
  let p = path.split(/[?#]/)[0].replace(/\/+$/, "") || "/";
  try { p = decodeURIComponent(p); } catch { /* a malformed escape stays as it is */ }
  return p;
}

/** May a reviewer open this page? */
export function reviewerMay(path: string): boolean {
  const p = plainPath(path);
  if (NEVER.test(p)) return false;
  const at = path.indexOf("?");
  if (at >= 0 && !queryMay(path.slice(at + 1))) return false;
  return REVIEWER_PAGES.some((e) => p === e.path || (e.under && p.startsWith(e.path + "/")));
}

type Env = Record<string, string | undefined>;

/** The switch: on only when REVIEWER_LINKS is "on". */
export function switchedOn(env: Env): boolean {
  return (env.REVIEWER_LINKS ?? "").trim().toLowerCase() === "on";
}

export function expired(now: Date): boolean {
  return now.getTime() > Date.parse(EXPIRES);
}

/** Seconds from now to EXPIRES (0 once past): the cookie's life. */
export function secondsLeft(now: Date): number {
  return Math.max(0, Math.floor((Date.parse(EXPIRES) - now.getTime()) / 1000));
}

/** A token as the address carries it: 32 to 64 letters, digits, "-" or "_" (scripts/reviewer_token.py makes 43). */
export const TOKEN_SHAPE = /^[A-Za-z0-9_-]{32,64}$/;

/** The digest the cookie and REVIEWER_TOKENS hold: SHA-256 of "erw-reviewer:<token>", in hex. */
export async function reviewerDigest(token: string): Promise<string> {
  const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(`erw-reviewer:${token}`));
  return [...new Uint8Array(d)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

/** REVIEWER_TOKENS read: "reviewer-1:<hex>,reviewer-2:<hex>". A label not of the eight, or a digest not 64 hex
 * characters, is left out. */
export function tokensOf(env: Env): [string, string][] {
  const out: [string, string][] = [];
  for (const part of (env.REVIEWER_TOKENS ?? "").split(/[,\s]+/)) {
    const i = part.indexOf(":");
    if (i <= 0) continue;
    const label = part.slice(0, i).trim(), dig = part.slice(i + 1).trim().toLowerCase();
    if ((LABELS as readonly string[]).includes(label) && /^[0-9a-f]{64}$/.test(dig)) out.push([label, dig]);
  }
  return out;
}

/** The labels REVIEWER_OFF switches off. */
export function offOf(env: Env): Set<string> {
  return new Set((env.REVIEWER_OFF ?? "").split(/[,\s]+/).map((s) => s.trim()).filter(Boolean));
}

/** The reviewer's cookie read from a request's Cookie header (for a route handler: Thesis Builder's and Ask's caps). */
export function cookieFromHeader(header: string | null | undefined): string | undefined {
  for (const part of (header ?? "").split(";")) {
    const i = part.indexOf("=");
    if (i > 0 && part.slice(0, i).trim() === REVIEWER_COOKIE) return part.slice(i + 1).trim();
  }
  return undefined;
}

/** Whose cookie is this: a label, or null when the switch is off, the date is past, or the digest is no live token's.
 * Every digest is compared, each in constant time (as session 371's cookieOpens compares). */
export async function reviewerOf(have: string | undefined, env: Env, now: Date): Promise<string | null> {
  if (!switchedOn(env) || expired(now) || !have || !/^[0-9a-f]{64}$/.test(have)) return null;
  const off = offOf(env);
  let found: string | null = null;
  for (const [label, want] of tokensOf(env)) {
    let d = 0;
    for (let i = 0; i < want.length; i += 1) d |= have.charCodeAt(i) ^ want.charCodeAt(i);
    if (d === 0 && !off.has(label) && found === null) found = label;
  }
  return found;
}

/** Session 14000 (look B, the mockup's header): a reviewer's header menu, exactly the six of the mockups
 * (docs/brand/lookb-artboards.md, every section's <header>), in this order, as plain links, with no dropdown, no
 * greyed entry and none of the Digest, Roundup, Email, Data or Start links. Every href is one reviewerMay opens
 * (tested). The internal view and a visitor keep lib/pages.ts's menus (components/Nav.tsx). */
export const REVIEWER_NAV: readonly { label: string; href: string }[] = [
  { label: "Grid", href: "/grid" },
  { label: "Datacenters", href: "/cost-of-power" },
  { label: "Ask", href: "/ask" },
  { label: "Research", href: "/research" },
  { label: "Thesis Builder", href: "/thesis" },
  { label: "About", href: "/about" },
];
