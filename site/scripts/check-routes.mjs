// Energy Research Warehouse (ERW) site: the route check (session 29).
//
//   npm run build && npm start                       (the site on http://localhost:3000)
//   node scripts/check-routes.mjs [base-url] [baseline-url]
//
// GETs every page (never /api/ask, which calls the Claude API) and fails on:
//   1. a status other than 200;
//   2. the word "undefined" in the page's visible text (scripts and tags removed);
//   3. more "no data" blocks (components/NoData.tsx) than the same page shows at baseline-url, the site as it
//      was before a change (default: SITE_URL from the environment or ../.env): a table that is empty where
//      the page showed data before.
// Prints one line per page and a summary; exits 1 if any page fails. Session 29 wrote it for the table
// consolidation, which renamed every table the grid, mix, markets and prices pages read.
// Session 67, the release gate (lib/release.ts): the pass above runs with the internal cookie (/internal/unlock with
// INTERNAL_COSTS_TOKEN from the environment, site/.env.local or ../.env), so it still covers every page. A second pass
// runs without it, as a visitor: each live page must open as itself, each page in review must show the in-review page
// (status 200, marked noindex), and the home page's menu must list the pages in review greyed. The API routes are not
// behind the gate; one of them is asked without the cookie to confirm it.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { unlockPost } from "./browser.mjs";   // session 301: the internal view by the form's door, no token in an address

const here = path.dirname(fileURLToPath(import.meta.url));
function env(name) {
  if (process.env[name]) return process.env[name];
  for (const f of [path.join(here, "..", ".env.local"), path.join(here, "..", "..", ".env")]) {
    if (!fs.existsSync(f)) continue;
    for (const line of fs.readFileSync(f, "utf-8").split(/\r?\n/)) {
      const m = line.match(/^([A-Z_]+)=(.*)$/);
      if (m && m[1] === name) return m[2].trim().replace(/^"|"$/g, "");
    }
  }
  return undefined;
}
const { statusOf, RELEASE } = await import("../lib/release.ts");
const base = (process.argv[2] ?? "http://localhost:3000").replace(/\/$/, "");
const baseline = (process.argv[3] ?? env("SITE_URL") ?? "").replace(/\/$/, "");

const PAGES = [
  "/", "/privacy", "/board", "/emissions", "/storage", "/prices", "/prices/ercot%3AHB_HUBAVG", "/prices/caiso%3ATH_SP15_GEN-APND", "/prices/miso%3AINDIANA.HUB",
  "/prices/spp%3ASPPSOUTH_HUB", "/prices/nyiso%3AN.Y.C.", "/board?s=ercot-hb-hubavg-da", "/grid", "/mix", "/mix?ba=erco&state=TX",
  "/mix?ba=ciso&state=CA", "/curtailment", "/consumption", "/data", "/data/standard", "/explorer/ercot-peak-premium", "/explore/ercot-peak-premium",  /* session 403 */
  "/deals", "/map", "/datacenters", "/companies", "/policy", "/digest", "/roundup", "/analysis", "/research", "/research?grid=ERCOT&topic=batteries", "/analysis/card/gas_sets_price", "/analysis/2026-W40", "/about", "/terms",
  "/subscribe", "/ask",
  "/data/licenses",  // session 471: the licensing record, in review
  "/ask/ercot", "/ask/ercot?from=%2Fshoulder&title=The+shoulder+hours&s_grid=ERCOT&s_month=2025-01",  // session 92: Ask ERCOT, the reference version (the page only: the check never asks the model)
  "/mix/v2", "/mix/v2?grid=caiso&period=2026-04&vs=ercot", "/mix/v2?grid=pjm&period=2024", "/data/methods/generation_mix_hourly",  // session 94: the energy mix, version 2, in review
  "/queues", "/queues?grid=ercot&tech=battery", "/queues?grid=miso&tech=offshore_wind", "/data/methods/interconnection_queue_summary",  // session 95: the interconnection queue explorer, in review
  "/explore/interconnection", "/explore/interconnection?queue=ercot&measure=mw", "/explore/interconnection?queue=isone",  // session 405: the interconnection explorer, in review
  "/prices/compare", "/prices/compare?period=month&market=rtm&sort=spread", "/data/methods/hub_price_comparison",  // session 96: where power is cheap, in review
  "/data/methods/price_board",  // session 132: the one price board (/board/v3, /board/v4 and /markets redirect to it)
  "/demand", "/demand?area=caiso&rank=peak", "/demand?area=us48&rank=ytd", "/data/methods/demand_growth",  // session 97: the demand growth explorer, in review
  "/explore/demand-growth", "/explore/demand-growth?grid=us48&window=peak", "/explore/demand-growth?grid=caiso&window=m08",  // session 404: the demand growth explorer, in review
  "/demand?view=weather", "/demand?view=weather&figure=night&year=2026", "/demand?view=weather&figure=winter&year=2023", "/data/methods/demand_weather",  // session 152: the second view of the one demand page (demand growth with the weather taken out, sessions 126 and 129), in review
  "/demand/weather", "/demand/weather?figure=night&year=2026",  // session 126: the address the view was built at (since session 152 these redirect to /demand?view=weather)
  "/curtailment/v2", "/curtailment/v2?period=2026-05", "/curtailment/v2?period=2019", "/data/methods/caiso_curtailment_intervals",  // session 98: curtailment, version 2 (since session 144 these redirect to /curtailment)
  "/curtailment?grid=ercot&place=HB_WEST", "/curtailment?grid=spp", "/curtailment?grid=nyiso", "/data/methods/curtailment",  // session 144: the one curtailment page, in review
  "/supply", "/supply?g=gasstor,position&s=eia-wcestus1", "/data/methods/supply_and_trade",  // session 134: Supply and trade, in review
  "/map?kind=operating,planned&grid=ercot,caiso&status=u,v&state=CA,TX", "/map?kind=none", "/map/v2", "/map/v2?grid=ercot", "/data/methods/energy_projects",  // session 167: the one project map (/map/v2 redirects to it), in review
  "/thesis", "/thesis?run=no-such-run&tab=funnel",  // session 135: Thesis Builder, in review and internal (the page only: the check never queues a run; scripts/check-thesis.mjs covers its two API routes)
  // session 35: the seven grid pages
  "/network/v3", "/network/v3?view=day&t=2021-02-15&grid=ERCO&prices=1&trace=1",  // session 93: version 3 (since session 168 these redirect to /network, which is version 3)
  "/network?view=day&t=2021-02-15&grid=ERCO&prices=1&trace=1",  // session 168: a shared view of the one network page
  "/network", "/grid/ercot", "/grid/caiso", "/grid/pjm", "/grid/nyiso", "/grid/isone", "/grid/miso", "/grid/spp",
  // session 36B: the Historical Event Analyzer
  "/events", "/events/uri-2021", "/events/covid-2020",
  "/cost-of-power", "/cost-of-power/seller", "/data/methods/cost_of_power", "/data/methods/event_study",  // the seller's tab: session 51
  // session 67: what a battery earns, its two grids, and the methods pages the live tools link to
  "/cost-of-power/battery", "/cost-of-power/battery?grid=caiso&dur=2&strat=dayahead", "/cost-of-power/battery?grid=ercot&dur=8&strat=foresight",
  "/data/methods/battery_stack", "/data/methods/grid_network", "/data/methods/storage",
  "/data/methods/battery_earns_algorithm",  // session 178: the battery page, every number step by step (in review)
  "/data/methods/generator_earns_algorithm", "/cost-of-power/seller?iso=ercot&asset=solar&hub=HB_WEST",  // session 183: the seller page, every number step by step, and the page priced at another hub (in review)
  "/data/methods/datacenter_pays_algorithm",  // session 190: "What a datacenter pays", every number step by step (in review)
  // session 72 (session 69's finish): the storage build-out, in review
  "/storage/buildout", "/storage/buildout?grid=ercot&measure=mwh", "/data/methods/storage_buildout",  // since session 239 the two addresses redirect to /storage?tab=buildout
  // session 239: six pages hold what thirteen held, each as tabs of one address (lib/tabs.ts). The tabs are asked here;
  // the old addresses stay in this list, each answering through its redirect (next.config.ts)
  "/storage?tab=buildout", "/storage?tab=buildout&grid=ercot&measure=mwh", "/storage?tab=owners", "/storage?tab=owners&grid=caiso",
  // (the consumption view of /demand is asked at /consumption, above, through its redirect: its table writes "no data" in
  // three cells, as /consumption did, and a baseline that still draws /demand?view=consumption as the metered view
  // would read those three as new; ask it by its own address once the baseline holds the view)
  "/severance?tab=lease", "/prices?tab=ercot", "/deals?tab=tracker", "/deals?tab=tracker&party=Constellation", "/deals?tab=companies",
  "/map?tab=resources", "/map?tab=resources&on=oil_gas_basins,plants_operating&z=2&c=-101,32", "/deals/v2", "/deals/v2?view=ai", "/seller/v2", "/datacenters/v2",  // session 241: /datacenters/v2 redirects to /datacenters, which draws its blocks
  "/datacenters?view=grids",  // session 468: the tracker by grid (in review)
  "/datacenters?view=facilities",  // session 30049: the facilities, no longer the page's own address
  "/shoulder", "/shoulder?grid=caiso&month=2025-07", "/data/methods/shoulder_hours",  // session 75
  "/contracts", "/contracts?product=capacity",  // session 83
  "/storage/owners", "/storage/owners?grid=caiso", "/storage/owners?grid=isone",  // session 87
  "/battery/customer",  // session 88: a static page; scripts/check-no-request.mjs types into it in a real browser
  // session 86: the grids in review on the live battery page (open in the internal view; a visitor gets ERCOT)
  "/cost-of-power/battery?grid=nyiso&dur=4&strat=dayahead", "/cost-of-power/battery?grid=spp&dur=2&strat=foresight",
  "/play/battery", "/play/battery?mode=hard",  // session 63: the simple page and the full game; session 289: one page, three modes (?more=1 redirects)
  "/play/ev",  // session 294: the EV game
  "/demos", "/demos/battery", "/demos/network", "/demos/datacenter",  // session 11803: the three demos, in no menu; open to visitors since session 11808
  "/tour", "/tour/1", "/tour/7",  // session 53: the guided tour; session 292: its stops, the first and the last
  "/data/methods/battery_game",  // session 50
  "/severance", "/severance/lease", "/data/methods/severance",
  "/impact", "/impact?tech=natural_gas&state=dc", "/data/methods/economic_impact",
  "/map?tab=queues", "/map?tab=queues&iso=isone",  // session 349: the map's Queues tab  // session 347: the economic impact tool, a state JEDI gives no figure for, its method
  "/learn/bill",
  "/learn/problems", "/learn/problems/know-your-grid", "/learn/problems/prices-and-your-bill", "/learn/problems/when-the-grid-broke", "/learn/problems/storage-and-taxes",
  "/learn/problems/networks-and-money",  // session 55: set E
  "/events/caiso-heat-2020", "/events/elliott-2022", "/events/ercot-heat-2023",
  "/events/caiso-heat-2022",  // session 58
  "/events/cold-2025", "/events/east-heat-2025",  // session 64
  "/events/cold-2026",  // session 319
  "/grid/caiso/alerts",  // session 60: the Flex Alert scorecard
  "/cost-of-power/battery/awards", "/data/methods/ercot_storage_dam_awards",  // session 115: the storage fleet's day-ahead awards (in review)
  "/data/methods/ercot_storage_dam_offers",  // session 116: what the storage fleet offered day-ahead (in review; the awards page's new section reads it)
  "/data/methods/ercot_storage_realtime",  // session 120: the storage fleet in real time (in review; the awards page's last section reads it)
  "/cost-of-power?grid=pjm", "/cost-of-power?grid=miso", "/cost-of-power?grid=caiso",  // session 154: "Rules in motion" in the section "How soon" (in review): an address that names PJM shows PJM's rules, one that names MISO the pause; scripts/check-datacenter.mjs reads the block against its file
  "/mix/clean", "/mix/clean?grid=caiso&year=2026", "/mix/clean?grid=nyiso&year=2024", "/data/methods/clean_energy",  // session 122: how clean, and when (in review)
  "/resources", "/resources?on=oil_gas_basins,plants_operating&z=2&c=-101,32",  // session 146: where the resources are (in review; scripts/check-resources.mjs opens it in a real browser)
  "/mix/stress", "/mix/stress?grid=caiso&year=2026", "/mix/stress?grid=nyiso&year=2025", "/data/methods/grid_stress",  // session 123: how hard the system works (in review)
  // session 237: the Grid tool, one page (in review): the eight choices, the six views, a view's own state, and old
  // addresses whose words the tool reads (the network's grid=ERCO, the mix's ba). The addresses above that redirect into
  // it (/network, /mix, /emissions, /mix/clean, /mix/stress, /grid/<iso>) stay in this list and are followed
  "/grid?grid=ercot", "/grid?grid=caiso", "/grid?grid=pjm", "/grid?grid=miso", "/grid?grid=nyiso", "/grid?grid=isone", "/grid?grid=spp", "/grid?grid=us48",
  "/grid?grid=ercot&view=network", "/grid?grid=ercot&view=mix", "/grid?grid=ercot&view=clean", "/grid?grid=ercot&view=exchange", "/grid?grid=ercot&view=ask",
  "/grid?grid=us48&view=network", "/grid?grid=us48&view=mix", "/grid?grid=us48&view=clean", "/grid?grid=us48&view=exchange", "/grid?grid=us48&view=ask", "/grid?grid=nyiso&view=ask&q=What+was+the+highest+demand+this+week%3F",
  // session 299: the Gravity tab, the Ask panel's flag, and the old words (now, exchange, ask) that still resolve
  "/grid?grid=ercot&view=gravity&shape=gravity", "/grid?grid=us48&view=gravity&shape=gravity", "/grid?grid=ercot&view=now", "/grid?grid=caiso&ask=1",
  "/grid?grid=caiso&view=mix&mix=day&period=2026-04", "/grid?grid=pjm&view=mix&mix=stress&year=2025", "/grid?grid=ercot&view=network&net=day&t=2021-02-15&node=ERCO&prices=1&trace=1&shape=map",
  "/grid?view=network&grid=BPAT", "/grid?view=mix&ba=ciso&state=CA", "/grid?grid=nowhere&view=nothing",
  "/storage/places", "/storage/places?a=st:TX&b=us", "/queues/places", "/map?tab=projects",  // session 8014 (chain 581, parts D and F1)
  "/curtailment/where-when", "/curtailment/where-when?a=spp&b=caiso&year=all&fuel=wind", "/curtailment/where-when?a=ercot%3AHB_WEST&b=caiso%3ATH_SP15_GEN-APND&year=2025",  // session 8014 (chain 581, part C): where and when power is spare (in review)
  "/states", "/states?a=CA&b=WV", "/states?a=DC&b=US&from=2020", "/states?a=zz",  // session 8014 (chain 581, part B): every state on one page (in review)
  "/congestion", "/congestion?op=caiso&year=all", "/congestion?op=spp&a=spp%3ASPPSOUTH_HUB&b=caiso%3ATH_SP15_GEN-APND", "/congestion?op=zz&c=zz&a=zz",  // session 9000 (chain 601, part C): congestion (in review)
  "/conditions", "/conditions?a=spp&b=caiso", "/conditions?a=ercot&event=uri_2021", "/conditions?a=caiso&day=2020-08-14", "/conditions?a=zz&event=zz&day=zz",  // session 9000 (chain 601, part G): grid conditions (in review)
  "/forecast", "/forecast?b=region-cal", "/forecast?a=region-cal&b=region-tex&s=price&m=mae", "/forecast?a=zz&b=zz&s=zz&day=zz&m=zz",  // session 10401 (chain 720, part C): the ERW forecast (in review)
  "/equities", "/equities?a=XOM&b=CVX&p=wti&win=3m", "/equities?seg=regulated_utilities&sort=ticker&dir=desc", "/equities?a=zz&b=zz&p=zz&win=zz&seg=zz&sort=zz",  // session 10402 (chain 720, part D): energy equities (in review)
  "/industry", "/ai-energy",  // session 8013 (chain 505, part B): energy use by industry, and energy per AI query as published (in review)
  "/policy?view=week", "/policy?view=week&days=30", "/policy?view=week&days=30&agency=ferc&topic=large_load&grid=pjm&large=1", "/policy?view=week&grid=miso", "/data/methods/policy_monitor",  // session 157: "What changed this week", the second view of the policy monitor (in review; scripts/check-policy.mjs opens it in a real browser)
];

function visible(html) {
  return html
    .replace(/<script[\s\S]*?<\/script>/gi, " ")
    .replace(/<style[\s\S]*?<\/style>/gi, " ")
    .replace(/<[^>]+>/g, " ")
    .replace(/&[a-z#0-9]+;/gi, " ");
}
const noData = (html) => (visible(html).match(/\bno data\b/g) ?? []).length;

/** The internal view's cookies from a site's /internal/unlock, as a Cookie header; "" when the site does not accept the token. */
async function unlock(site) {
  const token = env("INTERNAL_COSTS_TOKEN");
  if (!token) return "";
  try {
    const r = await unlockPost(site, token);
    return (r.headers.getSetCookie?.() ?? []).map((c) => c.split(";")[0]).join("; ");
  } catch {
    return "";
  }
}

async function get(url, cookie = "") {
  try {
    const r = await fetch(url, { redirect: "follow", headers: cookie ? { Cookie: cookie } : {} });
    return { status: r.status, html: await r.text(), robots: r.headers.get("x-robots-tag") ?? "" };
  } catch (e) {
    return { status: 0, html: "", robots: "", error: String(e) };
  }
}
const inReview = (html) => html.includes('data-in-review="1"');

const cookie = await unlock(base);
if (!cookie) {
  console.log(`route check FAILED: ${base}/internal/unlock did not give the internal cookie (INTERNAL_COSTS_TOKEN missing here, or not the server's): the pages in review cannot be covered`);
  process.exit(1);
}
const baseCookie = baseline ? await unlock(baseline) : "";

let bad = 0;
console.log("== pass 1: every page, with the internal cookie");
for (const page of PAGES) {
  const now = await get(base + page, cookie);
  const msgs = [];
  if (now.status !== 200) msgs.push(`status ${now.status}${now.error ? ` (${now.error})` : ""}`);
  if (inReview(now.html)) msgs.push("the in-review page, although the internal cookie was sent");
  const text = visible(now.html);
  // session 2777: not a URL's path (a host's redirect to /undefined, as lustat.statec.lu's, recorded on /data/licenses)
  const undef = text.match(/.{0,60}(?<!\/)\bundefined\b.{0,60}/);
  if (undef) msgs.push(`"undefined" in the page: ...${undef[0].replace(/\s+/g, " ").trim()}...`);
  let before = null;
  if (baseline) {
    const b = await get(baseline + page, baseCookie);
    // a baseline that shows its in-review page (its gate is on and it did not accept the token) is no baseline for the page
    if (b.status === 200 && !inReview(b.html)) before = noData(b.html);
  }
  const n = noData(now.html);
  if (before !== null && n > before) msgs.push(`${n} "no data" blocks, ${before} before (${baseline})`);
  bad += msgs.length ? 1 : 0;
  console.log(`${msgs.length ? "FAIL" : "ok  "} ${page}: ${now.status}, ${n} "no data"${before === null ? "" : ` (before ${before})`}`
    + (msgs.length ? `; ${msgs.join("; ")}` : ""));
}
console.log(`route check, pass 1: ${PAGES.length - bad} of ${PAGES.length} pages pass${baseline ? `, against ${baseline}` : " (no baseline)"}`);

console.log("== pass 2: as a visitor, without the cookie");
let bad2 = 0, nLive = 0, nReview = 0;
for (const page of PAGES) {
  const want = statusOf(page);
  const now = await get(base + page);
  const msgs = [];
  if (now.status !== 200) msgs.push(`status ${now.status}${now.error ? ` (${now.error})` : ""}`);
  if (want === "live") {
    nLive++;
    if (inReview(now.html)) msgs.push("a live page shows the in-review page");
  } else {
    nReview++;
    if (!inReview(now.html) || !visible(now.html).includes("This tool is in review and will open when it is approved")) msgs.push("a page in review does not show the in-review page");
    if (!/noindex/.test(now.robots) && !/<meta name="robots" content="[^"]*noindex/.test(now.html)) msgs.push("the in-review page is not marked noindex");
    if (/data-check=/.test(now.html)) msgs.push("the in-review page carries a number of the tool");
  }
  bad2 += msgs.length ? 1 : 0;
  console.log(`${msgs.length ? "FAIL" : "ok  "} ${page}: ${want}${msgs.length ? `; ${msgs.join("; ")}` : ""}`);
}
{
  // the menu, as a visitor sees it on the home page: every page of the list is named, the ones in review greyed
  const home = await get(base + "/");
  const { PAGES: ALL_LISTED, GROUPS, NEWSLETTERS_PAUSED } = await import("../lib/pages.ts");
  // session 12205 (chain 800): while the newsletters are paused (row 217, Samuel's answer 9 of 30 November 2026) the
  // header draws no Digest, Roundup or Email button, so the menu is not asked to name them
  const ASIDE = new Set(GROUPS.filter((g) => g.aside).flatMap((g) => g.pages.map((p) => p.href)));
  const LISTED = NEWSLETTERS_PAUSED ? ALL_LISTED.filter((p) => !ASIDE.has(p.href)) : ALL_LISTED;
  const msgs = [];
  // session 12210 (chain 800, hostile read item 10, Samuel's word of 4 December 2026): the HTML a server sends is the
  // reviewer's view (components/Reviewer.tsx), the visitor's greyed menu is drawn in the browser once /api/reviewer
  // answers. So the HTML names every page of the reviewer's menu (components/Nav.tsx REVIEWER_MENUS) and no battery,
  // storage, seller or game page (lib/reviewer.ts NEVER), and still links no page in review. Until 12210 this block
  // asked the HTML for every page of the list, greyed: the visitor's menu, with "Batteries" and "Home battery game".
  const { NEVER, reviewerMay } = await import("../lib/reviewer.ts");
  const esc = (s) => s.replace(/&/g, "&amp;").replace(/'/g, "&#x27;");
  // session 203: the menu shows a page's short menu name where it has one ("Batteries" for "What a battery earns")
  const shownOf = (p) => p.menu ?? p.label;
  // session 14000 (look B, the mockup's header): the reviewer's menu is lib/reviewer.ts REVIEWER_NAV, six plain names,
  // where until 14000 it was lib/pages.ts's groups filtered by reviewerMay
  const { REVIEWER_NAV } = await import("../lib/reviewer.ts");
  for (const n of REVIEWER_NAV) {
    if (!reviewerMay(n.href)) msgs.push(`the reviewer's menu names "${n.label}" (${n.href}), a page the reviewer link does not open`);
    if (!home.html.includes(`data-reviewer-nav="${n.href}"`)) msgs.push(`the reviewer's menu does not name "${n.label}"`);
  }
  for (const p of LISTED.filter((x) => NEVER.test(x.href))) {
    if (home.html.includes(`>${esc(shownOf(p))}<`)) msgs.push(`the HTML names the closed page "${shownOf(p)}" (${p.href})`);
  }
  const greyed = (home.html.match(/class="[^"]*gate-review/g) ?? []).length;
  const reviewHrefs = new Set(LISTED.filter((p) => statusOf(p.href) === "review").map((p) => p.href));
  const linked = [...home.html.matchAll(/<a [^>]*href="([^"#?]*)/g)].map((m) => m[1]).filter((h) => reviewHrefs.has(h));
  if (linked.length) msgs.push(`a page in review is a link on the home page: ${[...new Set(linked)].join(", ")}`);
  // the API is not behind the gate (the game and the scheduled jobs read it): one read-only route, as a visitor
  const api = await get(base + "/api/play/top");
  if (inReview(api.html)) msgs.push("/api/play/top shows the in-review page: the gate must not cover the API");
  bad2 += msgs.length ? 1 : 0;
  console.log(`${msgs.length ? "FAIL" : "ok  "} the menu and the API as a visitor: ${greyed} greyed items, /api/play/top ${api.status}${msgs.length ? `; ${msgs.join("; ")}` : ""}`);
}
console.log(`route check, pass 2: ${nLive} live pages and ${nReview} pages in review asked as a visitor; ${bad2} failed. The list holds ${Object.values(RELEASE).filter((v) => v === "live").length} live entries.`);
process.exit(bad || bad2 ? 1 : 0);
