// Session 67: the release gate's curtain (lib/release.ts, docs/release-gate.md). A visitor who asks for a page in
// review is shown the short in-review page at the same address; a browser holding the internal cookie
// (/internal/unlock) sees every page. The API routes, the internal routes and static files never come here.
//
// Session 5101 (docs/reviews/security-faults-2026-11-13.md, row 1): the App Router's transport addresses come here too.
// The host serves a page as data as well, at <page>.rsc and at <page>.segments/<segment>.segment.rsc (Vercel does;
// `next start` answers 404 there). The matcher below left every address with an extension alone, so the curtain never
// saw the second form: on 13 November 2026 /about.segments/about/__PAGE__.segment.rsc answered a visitor with the
// whole page while /about was in review. The matcher now runs on an address that ends in .rsc, and such an address
// takes the status of the page it stands for: without the internal cookie it answers 404. A browser never asks for
// these by path: its own prefetch names the page (and says what it wants in a header), and is shown the in-review
// page as before.
import { NextResponse } from "next/server";
import type { NextRequest } from "next/server";
import { COOKIE, cookieOpens, exempt, statusOf } from "@/lib/release";
// Session 12201 (chain 800, part B): the reviewer link (lib/reviewer.ts). /r/<token> sets the reviewer's cookie and goes
// to /start; the cookie opens the listed pages only, and only while the switch is on and the date not past.
import { REVIEWER_COOKIE, TOKEN_SHAPE, queryMay, reviewerDigest, reviewerMay, reviewerOf, secondsLeft } from "@/lib/reviewer";
import { fullViewOf } from "@/lib/fullpaths";   // session 13012: the internal view's second form of a cached page

const SEGMENTS = ".segments/";

/** The pages a transport address may stand for, and [] for any other path. Every reading is returned (Next reads
 * "<page>.segments/<segment>.segment.rsc" greedily, a host may read it otherwise): the address is as closed as the
 * most closed of them. "/index" is the home page's name in these addresses. */
export function pagesOf(path: string): string[] {
  const p = path.replace(/\/+$/, "");
  const low = p.toLowerCase();
  const out: string[] = [];
  const page = (s: string) => {
    const q = s.replace(/\/index$/i, "");
    out.push(q === "" ? "/" : q);
  };
  // the proxy may be handed the address with its last ".rsc" already taken off (Next's own adapter does that)
  if (low.endsWith(".segment.rsc") || low.endsWith(".segment")) {
    for (let i = low.indexOf(SEGMENTS); i >= 0; i = low.indexOf(SEGMENTS, i + 1)) page(p.slice(0, i));
  }
  if (low.endsWith(".rsc")) page(p.slice(0, -4));
  return out;
}

/** Session 12210 (chain 800, hostile read item 10, Samuel's word of 4 December 2026: "site/public/seller gated"): the
 * public folders of the closed tools. Until 12210 every address with a file extension was left alone, so the seller
 * tab's downloads (/seller/erw_2026_generator_hourly.csv, its .do and its .py, and the price files it reads) and the
 * battery page's (/battery/erw_2026_battery_dispatch.csv and its two files) were open to anyone while the tools were
 * shut (row M10). A file under either folder now answers 404 to a visitor and to a reviewer; the internal cookie still
 * opens it. The folders: site/public/seller (What a generator earns, /cost-of-power/seller) and site/public/battery
 * (What a battery earns, /cost-of-power/battery). No other folder of site/public belongs to a closed tool alone; the
 * demos' films are served by app/demos/media, not from site/public. A file address only: /battery/customer, a page,
 * keeps the curtain. */
export const CLOSED_FILES = /^\/+(seller|battery)\/(.*\/)?[^/]*\.[a-z0-9]+\/*$/i;
/** Session 12213 (chain 800, Samuel's ruling of 4 December 2026, "batteries are out"): the battery, storage, seller and
 * game files of three shared folders, which no page a reviewer may open reads, answer 404 as the two folders above do:
 *   - site/public/findings: the battery cards' downloads and pictures (batteries_lunch, batteries_lunch_grids,
 *     batteries_curtailment, siting_battery_swing and their CSVs, erw_2026_*_batteries.csv), the hourly curtailment
 *     card's CSV (erw_2026_caiso_curtailment_hourly.csv, the batteries' charging by the hour), and the library's
 *     replication script (erw_2026_research_replication.py), which names every card's file, the battery ones among
 *     them, and which no page links. Each battery card is shut by NEVER (/research/card/batteries_...), and /research
 *     draws no battery card for a reviewer (lib/researchhide.ts); the other cards' files stay open.
 *   - site/public/board/s: the price board's battery spreads (<hub>-<da|rt>-battery.json) and the storage points' basis
 *     (ercot-nodes-storage-basis-p50.json). The board (/board) is not a reviewer's page.
 *   - site/public/problems: the dated editions of the problem set "storage-and-taxes" (storage-and-taxes-d<N>.csv) and
 *     networks-and-money-e4.csv, the merchant battery's question. The problem sets (/learn/problems) are not a
 *     reviewer's pages.
 * A file in those folders whose name carries none of the words, and is not named here, is left alone (the matcher runs
 * there, and the rule answers "open").
 * Session 13011 (chain 800, window 2's /research read, finding FR1): the cards' rendered pictures,
 * site/public/findings/<card>_1080x1350.png and <card>_1600x900.png, every card's and not only a battery card's. They
 * predate the cards' rebuild of 4 December 2026 and draw battery words, NYISO and PJM's figure, and they answered anyone
 * by address. They answer 404 to a visitor and a reviewer as the files above do; the internal cookie still opens them
 * (the files stay on disk: tests 173 and 182 read them).
 * Chain 800, session 13060 (the laptop's audit of main, 5 December 2026, rows LA1, LA2 and LA48; Samuel's rulings
 * "batteries are out" and "held grids show license needed, no figure of their own operator"): two more folders.
 *   - site/public/analysis-files, the build's copy of docs/analysis (scripts/build-content.mjs): every file whose path
 *     carries a battery, storage, seller, game or shoulder word (the battery cards' pictures in findings/, the gallery's
 *     storage_evening_peak, watch_battery_* and watch_storage_* charts, the battery Roundups' social pictures and
 *     captions); every file of a week folder (<YYYY>-W<NN>/: chart_of_the_week.json, results.json and the pictures),
 *     whose page /research/<week> NEVER shuts and whose section of /research is drawn for the internal view alone; the
 *     gallery's charts of a template named for a held grid (watch_nyiso_reg: NYISO's own regulation prices, a held
 *     table, LA2) and of watch_dam_awards (ERCOT's storage awards, named so only in its title) and watch_spp_regup (held
 *     by warehouse/analysis/watch.py's HELD_WATCH since session 11405, its old chart file left; chain 800, session 13000); the three lists that
 *     name every template and table, battery ones among them (templates.json, tables.json, gallery/index.json: /research
 *     reads them from the content bundle on the server, never by address); and the cards' rendered pictures in
 *     findings/, the same files as FR1's above. The gallery's other charts stay open: /research's gallery fetches them.
 *   - site/public/network/story_<event>.json, the Network view's two stories, which carry EIA-930's battery megawatts by
 *     the hour and the storage table's name (LA48). The Network view reads a story at /grid/story/<event> (app/grid/story),
 *     which leaves those out for any request but the internal view's; the internal cookie still opens the files.
 * Chain 800, session 13122 (the laptop's audit rows LA71 to LA77; the same rulings, and "the seller's tables are held"): two
 * whole folders, since no page a reviewer may open reads them and each held files the rules above did not name.
 *   - site/public/problems, every file: the dated editions' question files (/problems/<date>/<set>-<question>.csv,
 *     lib/problemkit.ts) carried rows of held tables (cost_of_power_monthly for ISO-NE, MISO and NYISO, LA71), the seller
 *     tab's model (networks-and-money-e3 and -e5, LA75), batteries' discharge under names without a battery word
 *     (know-your-grid-a3 and -a5, LA76) and PJM's EIA-930 demand in Winter Storm Elliott (when-the-grid-broke-c3, LA77).
 *     Their pages (/learn/problems/<set>/<date>) are in review and link them; the internal view still opens them.
 *   - site/public/attention, every file: the week files of /attention (stories/<monday>.json, fetched by
 *     app/attention/AttentionView.tsx) carry the outlets' headlines and links of news_index, held for a license (LA72),
 *     storage stories and the outlet Energy-Storage.news (LA73), and the held grids' own newsrooms (LA74). /attention is
 *     in review, and its own fetch, from the internal view, carries the internal cookie.
 * Session 30080 (chain 970): findings/siting_gigawatt.csv and siting_flexible.csv, which carry the Texas commission's
 * transmission charge, held until its permission or the owner's word (tests/test_session4109_public_site.py). */
export const HELD_FILES = /^\/+(?:(?:findings|board|problems)\/(?:.*\/)?[^/]*(?:batter|storage|seller|game|shoulder)[^/]*\.[a-z0-9]+|findings\/(?:siting_(?:gigawatt|flexible)\.csv|erw_2026_caiso_curtailment_hourly\.csv|erw_2026_research_replication\.py)|findings\/(?:.*\/)?[^/]*_(?:1080x1350|1600x900)\.png|problems\/[^/]+\/networks-and-money-e4\.csv|analysis-files\/.*(?:batter|storage|seller|game|shoulder).*\.[a-z0-9]+|analysis-files\/\d{4}-w\d{2}\/.*\.[a-z0-9]+|analysis-files\/gallery\/(?:(?:[^/]*[^a-z/])?(?:pjm|miso|nyiso|isone|nyis|isne)(?:[^a-z/][^/]*)?|watch_dam_awards|watch_spp_regup)\/.*\.[a-z0-9]+|analysis-files\/(?:templates|tables|gallery\/index)\.json|analysis-files\/findings\/(?:.*\/)?[^/]*_(?:1080x1350|1600x900)\.png|network\/story_[^/]*\.json|problems\/(?:.*\/)?[^/]*\.[a-z0-9]+|attention\/(?:.*\/)?[^/]*\.[a-z0-9]+)\/*$/i;
/** Session 30081 (row C990-2, Samuel's yes of 22 December 2026): a tool's own files open with its page. Each folder below is one
 * page's; its files answer while that page's line in lib/release.ts says live, and 404 as before while it is in review. An address
 * with ".." in it is never opened this way. */
const PAGE_OF_FILES: [RegExp, string[]][] = [
  [/^\/+seller\//i, ["/cost-of-power/seller"]], [/^\/+battery\//i, ["/cost-of-power/battery"]], [/^\/+board\/s\//i, ["/board"]],
  // session 30086: the problem sets' question files, some of which carry the two tools' figures, so all three pages must be open. One
  // file, of the edition of 15 October 2026, holds ISO-NE's, MISO's and NYISO's prices and never opens
  [/^\/+problems\/(?!.*2026-10-15\/+prices-and-your-bill-b2)/i, ["/learn/problems", "/cost-of-power/seller", "/cost-of-power/battery"]]];
export function closedFile(path: string): boolean {
  let plain = path;
  try { plain = decodeURIComponent(path); } catch { /* a malformed escape stays as it is */ }
  const p = plain.split(/[?#]/)[0];
  const pages = p.includes("..") ? undefined : PAGE_OF_FILES.find(([folder]) => folder.test(p))?.[1];
  if (pages && pages.every((x) => statusOf(x) === "live")) return false;
  return CLOSED_FILES.test(p) || HELD_FILES.test(p);
}

/** What a browser without the internal cookie is answered at a path: the page itself ("open"), the in-review page at
 * the same address ("curtain"), or 404 ("closed": a transport address of a page in review, or since session 12210 a
 * closed tool's file). */
export type Gets = "open" | "curtain" | "closed";
export function visitorGets(path: string): Gets {
  let plain = path;
  try { plain = decodeURIComponent(path); } catch { /* a malformed escape stays as it is */ }
  if (closedFile(path)) return "closed";  // session 12210: before the transport addresses and the exempt files
  const pages = pagesOf(plain);
  if (pages.length > 0) return pages.every((p) => statusOf(p) === "live") ? "open" : "closed";
  return exempt(path) || statusOf(path) === "live" ? "open" : "curtain";
}

/** Session 12201: may a reviewer open this address? A transport address only when every page it may stand for is on the
 * list; any other address when it is a page on the list (never an exempt path, which the curtain does not cover). */
export function reviewerGets(path: string): boolean {
  let plain = path;
  try { plain = decodeURIComponent(path); } catch { /* a malformed escape stays as it is */ }
  const pages = pagesOf(plain);
  if (pages.length > 0) return pages.every((p) => reviewerMay(p));
  return !exempt(path) && reviewerMay(path);
}

const HIDE = { "X-Robots-Tag": "noindex", "Cache-Control": "private, no-store", "Referrer-Policy": "no-referrer" };

/** Session 12201: /r/<token>. With the switch on, before EXPIRES, a token of REVIEWER_TOKENS not switched off: the
 * cookie (its digest, never the token) and /start. Anything else: null, and the address answers the in-review page. */
async function reviewerDoor(req: NextRequest, path: string): Promise<NextResponse | null> {
  const m = /^\/r\/([^/]+)\/?$/.exec(path);
  if (!m || !TOKEN_SHAPE.test(m[1])) return null;
  const now = new Date();
  const dig = await reviewerDigest(m[1]);
  if (!(await reviewerOf(dig, process.env, now))) return null;
  const res = NextResponse.redirect(new URL("/start", req.url), 303);
  res.cookies.set(REVIEWER_COOKIE, dig, { httpOnly: true, secure: req.nextUrl.protocol === "https:", sameSite: "lax", path: "/", maxAge: secondsLeft(now) });
  for (const [k, v] of Object.entries(HIDE)) res.headers.set(k, v);
  return res;
}

export async function proxy(req: NextRequest) {
  const path = req.nextUrl.pathname;
  const gets = visitorGets(path);
  if (gets === "open") return NextResponse.next();
  const door = await reviewerDoor(req, path);
  if (door) return door;
  // session 12201: a reviewer's cookie opens the listed pages, and nothing else
  if (reviewerGets(path) && queryMay(req.nextUrl.searchParams ?? "") && (await reviewerOf(req.cookies.get(REVIEWER_COOKIE)?.value, process.env, new Date()))) {
    const res = NextResponse.next();
    for (const [k, v] of Object.entries(HIDE)) res.headers.set(k, v);
    return res;
  }
  const token = process.env.INTERNAL_COSTS_TOKEN;
  const have = req.cookies.get(COOKIE)?.value;
  // session 13012 (chain 800, G1 and P8; lib/fullpaths.ts): a cached page whose internal view carries more is drawn, for the
  // internal cookie alone, at its second address under /internal/full; the address in the browser stays the page's
  const full = fullViewOf(path);
  if (full && (await cookieOpens(have, token))) {
    const url = req.nextUrl.clone();
    url.pathname = full;
    return NextResponse.rewrite(url);
  }
  if (await cookieOpens(have, token)) return NextResponse.next();   // session 371: constant time (docs/security.md, S1)
  if (gets === "closed") {
    return new NextResponse("Not found", { status: 404, headers: { "X-Robots-Tag": "noindex", "Cache-Control": "private, no-store" } });
  }
  const url = req.nextUrl.clone();
  url.pathname = "/in-review";
  url.search = `?path=${encodeURIComponent(path)}`;
  const res = NextResponse.rewrite(url);
  res.headers.set("X-Robots-Tag", "noindex");
  res.headers.set("Cache-Control", "private, no-store");
  return res;
}

// An address with a file extension is left alone (a CSV route applies its page's status itself), unless the
// extension is .rsc in any case: those are the transport addresses above. Session 12210 (chain 800, hostile read item
// 10, Samuel's word of 4 December 2026): nor is a file under /seller/ or /battery/ (CLOSED_FILES above), in any case and
// after any number of slashes, nor an address whose first part carries an escape (%73eller), which the proxy decodes.
// Session 12213: nor a file under /findings/, /board/ or /problems/ (HELD_FILES above): the rule decides there, and
// answers "open" for a file it does not name. Session 13060: nor a file under /analysis-files/ or /network/, the same way.
// Session 13122: nor a file under /attention/, which HELD_FILES closes whole, as it does /problems/.
export const config = {
  matcher: ["/((?!api/|internal/|_next/|in-review$|(?!/*(?:[aA][nN][aA][lL][yY][sS][iI][sS]-[fF][iI][lL][eE][sS]|[nN][eE][tT][wW][oO][rR][kK]|[aA][tT][tT][eE][nN][tT][iI][oO][nN])/)(?!/*(?:[fF][iI][nN][dD][iI][nN][gG][sS]|[bB][oO][aA][rR][dD]|[pP][rR][oO][bB][lL][eE][mM][sS])/)(?!/*(?:[sS][eE][lL][lL][eE][rR]|[bB][aA][tT][tT][eE][rR][yY])/)(?![a-zA-Z0-9%]*%)(?!.*\\.[rR][sS][cC]$).*\\.[a-zA-Z0-9]+$).*)"],
};
