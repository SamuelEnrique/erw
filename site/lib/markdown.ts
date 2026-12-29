// Energy Research Warehouse (ERW) site: committed markdown (digests, the data standard,
// method documents) rendered to HTML. Links between repository files become site pages
// where the site has one, and GitHub links otherwise.
import "server-only";
import path from "node:path";
import { Marked, type Tokens } from "marked";
import docs from "@/content/docs.json";
import site from "@/data/site.json";
import { gated } from "@/lib/release";
import { NEVER, plainPath } from "@/lib/reviewer";   // session 12213: a held page's link keeps neither its address nor its words
import { archiveOf, chartSvg, dedupeOpening, digestMarkdown, fillDigest, holdRoundupGrids, sourceTrail, type ChartPoints, type DayKind, type Revision } from "@/lib/digest";

export type Docs = {
  built_at: string;
  digests: Record<string, string>;
  // session 17: the weekly briefs, by ISO week (YYYY-Www); session 23: the Energy Roundup where a week
  // has one (docs/roundup/), else the week's Energy Week (docs/weekly/)
  weeklies: Record<string, string>;
  weekly_source: Record<string, string>;
  latest: string;
  datastandard: string;
  // session 471: docs/licenses.md, and each publisher's verdict (warehouse/metadata/license_verdicts.csv), for
  // /data/licenses. Absent in a bundle built before session 471
  licenses?: string;
  license_verdicts?: { key: string; verdict: string; if_commercial: string; note: string }[];
  // session 12410: each table's publishers through its parents (warehouse/metadata/license_tables.csv). Absent in a bundle built before
  table_publishers?: Record<string, string[]>;
  methods: Record<string, string>;
  // session 15: warehouse/metadata/run_status.csv rows for EIA-930 that are not ok (gaps, failures)
  run_status_eia930: { run_id: string; table: string; market: string; status: string; detail: string }[];
  // session 23: Automated Analysis (docs/analysis/): each week's chart of the week and results, the templates, the gallery
  analysis: Analysis;
  // session 238: the Digest's chart of each day (docs/digest/charts/<date>.json, session 232): its one fact, its table
  // and source, for /research. Absent in a bundle built before session 238
  digest_charts?: Record<string, DigestChart>;
  // session 238: the names of the finding cards' downloads the site holds (site/public/findings/: csv, py, do)
  findings_files?: string[];
  // session 24: the tool counts by status, from docs/platform-tools.md
  platform: { total: number; yes: number; partial: number; no: number; planned: number };
  // session 14000: the whole warehouse as STATUS.md has it (scripts/build-content.mjs warehouseStatus); null when the file
  // could not be read, absent in a bundle built before session 14000
  warehouse_status?: { generated: string; all: { tables: number; rows: number }; public: { tables: number; rows: number };
    waiting?: { tables: number; rows: number; unread: number } } | null;   // chain 1010, LIB-07: the tables that wait for a publisher (absent in a status file written before)
  // session 21: warehouse/metadata/sources.csv, for /terms
  sources: { source: string; publisher: string; report: string; report_url: string; license: string; tables: string }[];
  // session 35: the grid pages' config (docs/grids/grids.json) and written layer (docs/grids/<slug>.md)
  grid_config: GridConfig[];
  grids: Record<string, string>;
  // session 314: the tables each grid's scoped chat reads, by rule (docs/grids/grid_tables.json, warehouse/chat/grid_tables.py)
  grid_tables?: { read_at: string; grids: Record<string, { tables: string[]; by: Record<string, string>; not_in_grids_json: string[]; grids_json_not_found: string[] }> };
};
export type GridConfig = {
  slug: string; iso: string; name: string; ba: string; entity: string; tz: string; tz_label: string;
  market_prefix: string | null; hub: { entity: string; label: string } | null;
  prices_public: boolean; prices_note?: string; prices_url?: string;
  queue_table: string | null; queue_url?: string;
  storage_entity: string | null; storage_source: "eia930" | "caiso" | null;
  states: Record<string, string>; names: string[]; tables: string[];
  utilities: string[]; // session 36A: utility names that place a datacenter facility in this grid
};
export type ChartOfWeek = {
  week: string; template: string; title: string; subtitle: string; note: string; caption: string; note_by: string;
  source_line: string; citations: string[]; tables: string[]; params: Record<string, unknown>;
  headline: { label: string; value: number; unit: string; period: string };
  notability_z: number; percentile: number; history_n: number; files: Record<string, string>; option: unknown; rule: string;
  // session 119: the finding the chart was picked for, in words the engine wrote from the table's numbers; absent on the
  // charts of the weeks before the rule changed
  finding?: string | null; picked_by?: string;
  change?: { compare: string; delta: number; previous_period: string; previous_value: number; score: number | null; earlier_changes: number; new_this_week: boolean } | null;
  also_moved?: { template: string; title: string; score: number | null; new_this_week: boolean; finding: string }[];
};
export type AnalysisResult = {
  template: string; params: Record<string, unknown>; title: string; subtitle: string;
  headline: { label: string; value: number; unit: string; period: string };
  history_n: number; notability_z: number | null; percentile: number | null; source_line: string; tables: string[];
  citations: string[]; option: unknown;
};
export type Analysis = {
  weeks: Record<string, ChartOfWeek>;
  results: Record<string, { week: string; picked: string; results: AnalysisResult[]; skipped: { template: string; reason: string }[] }>;
  templates: { template: string; title: string; public: boolean; method: string; params: Record<string, { default: unknown; choices: unknown }>; tables: string[] }[];
  gallery: { computed_at?: string; templates: { template: string; title: string; default: string; combos: Record<string, { params: Record<string, unknown>; file: string | null; reason?: string }> }[] };
};
export const DOCS = docs as unknown as Docs;

/** Session 238: one day's chart of the Digest, as warehouse/analysis/findings/daily_chart.py recorded it. */
export type DigestChart = { date: string; title: string; fact: string; table: string; source: string; unit: string; rule: string; rendered_at: string; image: string; proof: boolean;
  numbers: Record<string, number | string>;   // session 315: the record's own figures
  from?: string;   // chain 1010, TEA-25: the record's own source, "watch" or "scanner" (absent in a bundle built before)
  width?: number; height?: number;   // session 411: the picture's own size in pixels (absent in a bundle built before)
  image_600?: string;   // session 815: the phone picture (<date>-600.png), when the day has one
  points?: ChartPoints };   // session 1461: the plotted series, when the record keeps it (charts drawn since that session)
/** The days with a chart of the Digest, newest first (session 238). */
export function digestChartDays(): string[] {
  return Object.keys(DOCS.digest_charts ?? {}).sort().reverse();
}

/** The weeks with a chart of the week, newest first (session 23). */
export function analysisWeeks(): string[] {
  return Object.keys(DOCS.analysis?.weeks ?? {}).sort().reverse();
}

function sitePath(repoPath: string): string {
  const p = repoPath.split("\\").join("/");
  const [file, hash] = p.split("#");
  const tail = hash ? `#${hash}` : "";
  if (file === "docs/datastandard.md") return `/data/standard${tail}`;
  let m = file.match(/^docs\/methods\/([\w-]+)\.md$/);
  if (m) return `/data/methods/${m[1]}${tail}`;
  m = file.match(/^docs\/digest\/(\d{4}-\d{2}-\d{2})\.md$/);
  if (m) return `/digest/${m[1]}${tail}`;
  m = file.match(/^docs\/(?:weekly|roundup)\/(\d{4}-W\d{2})\.md$/);
  if (m) return `/roundup/${m[1]}${tail}`;
  // session 23: images of the analysis (the chart of the week), copied into public/analysis-files at build
  m = file.match(/^docs\/analysis\/(.+\.(?:png|svg|json))$/);
  if (m) return `/analysis-files/${m[1]}${tail}`;
  // session 232: the Digest's chart of the day (docs/digest/charts/<date>.png), copied into public/digest-charts at build
  m = file.match(/^docs\/digest\/charts\/(\d{4}-\d{2}-\d{2}(?:-600)?\.png)$/);
  if (m) return `/digest-charts/${m[1]}${tail}`;
  return `${site.repository}/blob/main/${p}`;
}

// Session 177 (docs/reviews/2026-10-10-security.md, M8): the markdown is written into the page as HTML, and marked
// passes raw HTML and any link scheme through. Most of it is the ERW's own documents, but the digests and the Roundup
// are written each day from news feeds and a model's words: a feed item that carried a tag or a script address would
// have reached every reader's page. So raw HTML in markdown is shown as the text it is, except what the documents use:
// a comment, an anchor (<a id="...">), and line breaks, subscripts and superscripts. And a link or an image may point
// to http, https, mailto, a page of this site, a place on the page or a repository file; any other scheme goes nowhere.
const SAFE_HTML = [/^<!--(?:(?!-->)[\s\S])*-->\s*$/, /^<a id="[A-Za-z0-9_-]{1,80}">(?:<\/a>)?\s*$/, /^<\/a>\s*$/, /^<br\s*\/?>\s*$/, /^<\/?(?:sub|sup)>\s*$/];
const escapeHtml = (s: string) => s.replace(/&(?!(?:[a-z0-9]+|#[0-9]{1,7}|#x[0-9a-f]{1,6});)/gi, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
/** Raw HTML found in markdown: itself when it is one of the few forms the documents use, else as text. */
export function safeHtml(raw: string): string {
  return SAFE_HTML.some((re) => re.test(raw)) ? raw : escapeHtml(raw);
}
/** May a link or an image of a document point here? */
export function safeHref(href: string): boolean {
  return !/^[a-z][a-z0-9+.-]*:/i.test(href.trim()) || /^(https?:|mailto:)/i.test(href.trim());
}

/** Session 581: a heading's id as GitHub writes it, from the heading's rendered HTML: its text, in lower case, without
 * punctuation but the hyphen and the underscore, each space a hyphen; a second heading of the same text gets "-1", a
 * third "-2" (one counter for each document rendered). */
export function headingSlugs(): { next: (html: string) => string } {
  const seen = new Map<string, number>();
  return {
    next(html: string): string {
      const text = html.replace(/<[^>]*>/g, "").replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&#39;/g, "'");
      const base = text.trim().toLowerCase().replace(/[^\p{L}\p{M}\p{N}\p{Pc}\- ]/gu, "").replace(/ /g, "-");
      const n = seen.get(base) ?? 0;
      seen.set(base, n + 1);
      return n ? `${base}-${n}` : base;
    },
  };
}

/** Render markdown that lives at `repoPath` (for example "docs/digest/2026-09-26.md"). Session 9818 (chain 610, part D):
 *  `under: true` for a document drawn inside a page that has its own title: every heading is set one level down (an
 *  h1 becomes an h2, an h5 an h6), so the page keeps one h1 and no level is skipped. */
export function render(md: string, repoPath: string, opts: { under?: boolean } = {}): string {
  const dir = path.posix.dirname(repoPath);
  const marked = new Marked({
    gfm: true,
    walkTokens(token) {
      if (token.type !== "link" && token.type !== "image") return;
      const t = token as Tokens.Link;
      if (!safeHref(t.href)) { t.href = "#"; return; }   // session 177: javascript:, data: and the like go nowhere
      // session 238: Automated Analysis is Research, at /research. A held document's link to the old address (a Roundup
      // written before the move) opens the new one, and where the link's words were the address they name the new one
      if (token.type === "link" && /^\/analysis(?=$|[/?#])/.test(t.href)) {
        const to = t.href.replace(/^\/analysis/, "/research");
        if (t.text === t.href && t.tokens?.length === 1 && t.tokens[0].type === "text") {
          (t.tokens[0] as Tokens.Text).text = to;
          t.tokens[0].raw = to;
          t.text = to;
        }
        t.href = to;
        return;
      }
      if (/^([a-z]+:|#|\/)/i.test(t.href)) return;
      t.href = sitePath(path.posix.normalize(path.posix.join(dir, t.href)));
    },
    renderer: {
      html(token) {
        return safeHtml(token.raw ?? token.text);   // session 177: a tag in a document is text, not markup
      },
      // session 815: the Digest's chart of the day offers its phone picture under 640 px when the day has one (the markdown
      // names the 1200 px picture; the build records the 600 px one beside it in digest_charts). Any other image as marked draws it.
      image({ href, title, text }) {
        const m = /^\/digest-charts\/(\d{4}-\d{2}-\d{2})\.png$/.exec(href);
        const phone = m ? DOCS.digest_charts?.[m[1]]?.image_600 : undefined;
        if (!safeHref(href)) return escapeHtml(text);
        // session 1461 (fault 41): a chart whose record keeps its points is drawn on the page, a hover on each point; the
        // picture stays the email's (and the page's for a chart drawn before)
        const drawn = m ? chartSvg(DOCS.digest_charts?.[m[1]]?.points, text) : "";
        if (drawn) return drawn;
        const alt = escapeHtml(text), t = title ? ` title="${escapeHtml(title)}"` : "";
        // session 1449 (fault 41, in part): a hover on the chart answers with its figures (the caption's values); the
        // point-by-point hover needs the series on the page, which the record does not hold
        if (!phone) return `<img src="${escapeHtml(href)}" alt="${alt}"${t || ` title="${alt}"`}>`;
        return `<img src="${escapeHtml(href)}" srcset="/digest-charts/${phone} 600w, ${escapeHtml(href)} 1200w" sizes="(max-width: 640px) 100vw, 640px" alt="${alt}"${t || ` title="${alt}"`}>`;
      },
      // session 581: each heading carries the id GitHub gives it, so a link to a place in a document (the documents'
      // own links, docs/methods/x.md#y, and the pages' links to /data/methods/x#y) lands where it names
      heading({ tokens, depth }) {
        const inner = this.parser.parseInline(tokens);
        return `<h${depth} id="${slugs.next(inner)}">${inner}</h${depth}>\n`;
      },
    },
  });
  const slugs = headingSlugs();
  const html = gateLinks(marked.parse(md, { async: false }) as string);
  return opts.under ? headingsUnder(html) : html;
}

/** Session 9818: every heading of rendered markup one level down, h6 kept as h6. */
export function headingsUnder(html: string): string {
  return html.replace(/<(\/?)h([1-6])(?=[\s>])/g, (_m, close: string, n: string) => `<${close}h${Math.min(6, Number(n) + 1)}`);
}

/** Session 67, the release gate (lib/release.ts): in rendered markdown a link to a page in review becomes greyed text
 * with the "in review" label, keeping its address in data-gate-href so the internal view can make it a link again
 * (components/GateRestore.tsx). */
export function gateLinks(html: string): string {
  return html.replace(/<a href="(\/[^"]*)"([^>]*)>([\s\S]*?)<\/a>/g, (all, href: string, _rest: string, text: string) =>
    heldLink(href) ? HELD_SPAN
      : gated(href) ? `<span class="gate-review" aria-disabled="true" data-gate-href="${href}">${text}<span class="gate-label">in review</span></span>` : all);
}

/** Session 12213 (chain 800, Samuel's ruling of 4 December 2026, "batteries are out"): a link to a page a reviewer may
 * never open (lib/reviewer.ts NEVER: a battery, storage, seller or game page, a held grid's page or note) keeps neither
 * its address nor its words in the HTML. The rendered page is one static page for every reader, so the server cannot
 * keep the words for the internal view alone: every reader is given the same neutral words, and the internal view
 * reaches the page by its own address. Live or in review, the rule is the same (a demo page is live). */
export const HELD_SPAN = `<span class="gate-review" aria-disabled="true" data-gate-held="1">a page in review</span>`;
export function heldLink(href: string): boolean {
  return NEVER.test(plainPath(href));
}

/** The weekly briefs' ISO weeks, newest first (session 17; the Energy Roundup since session 23). */
export function weeklyWeeks(): string[] {
  return Object.keys(DOCS.weeklies ?? {}).sort().reverse();
}

/** The dated digests, newest first. */
export function digestDates(): string[] {
  return Object.keys(DOCS.digests).sort().reverse();
}

/**
 * The first `n` items under "## Top of the industry" in a digest, each as markdown.
 * Returns null when the digest has no such section, so the page can say so.
 */
export function topItems(md: string, n: number): string[] | null {
  const start = md.indexOf("\n## Top of the industry");
  if (start < 0) return null;
  const rest = md.slice(start + 1);
  const next = rest.indexOf("\n## ", 3);
  const section = next < 0 ? rest : rest.slice(0, next);
  const items: string[] = [];
  let cur: string[] | null = null;
  for (const line of section.split("\n").slice(1)) {
    if (/^\d+\.\s/.test(line)) {
      if (cur) items.push(cur.join("\n"));
      cur = [line.replace(/^\d+\.\s/, "")];
    } else if (cur && line.trim() !== "") {
      cur.push(line.trim());
    }
  }
  if (cur) items.push(cur.join("\n"));
  return items.slice(0, n);
}

/** The digest's title line ("Energy Digest, 2026-09-26") and its first paragraph. */
export function digestTitle(md: string): string {
  const m = md.match(/^#\s+(.+)$/m);
  return m ? m[1].trim() : "";
}

/** Session 23: is a YYYY-MM-DD date a Saturday or Sunday (the digest has no weekend issue)? */
export function isWeekend(date: string): boolean {
  const d = new Date(`${date}T00:00:00Z`);
  return !Number.isNaN(d.getTime()) && (d.getUTCDay() === 0 || d.getUTCDay() === 6);
}

/** The ISO week (YYYY-Www) that holds a date: the Roundup that carries a weekend's stories. */
export function isoWeek(date: string): string {
  const d = new Date(`${date}T00:00:00Z`);
  const day = (d.getUTCDay() + 6) % 7; // Monday 0
  d.setUTCDate(d.getUTCDate() - day + 3); // the week's Thursday
  const year = d.getUTCFullYear();
  const jan4 = new Date(Date.UTC(year, 0, 4));
  const week = 1 + Math.round(((d.getTime() - jan4.getTime()) / 86400000 - 3 + ((jan4.getUTCDay() + 6) % 7)) / 7);
  return `${year}-W${String(week).padStart(2, "0")}`;
}

/**
 * Session 23: the digest archive by day, newest first. Session 402: every day from the first Digest to today (UTC), each
 * with what the Digest holds for it (lib/digest.ts dayKind): its Digest, a weekend (no weekend issue), today before
 * its Digest is written, or a weekday that passed without one (until this session such a day was left out of the
 * list and its address answered 404).
 */
export function archiveDays(today: string = new Date().toISOString().slice(0, 10)): { date: string; kind: DayKind }[] {
  return archiveOf(digestDates(), today);
}

/**
 * Session 402: a Digest rendered with its figures' keys (lib/digest.ts): each figure of the numbers section and of
 * the chart of the day is a span with data-check and data-raw, as components/Num.tsx draws one, or "license needed"
 * where its table is held (lib/license.ts); while news_index is held, the sections of stories read as held.
 */
export function renderDigest(md: string, date: string, now: Date = new Date(), revisions: Record<string, Revision> = {}): string {
  const chart = DOCS.digest_charts?.[date] ?? null;
  const t = digestMarkdown(md, date, chart ? { table: chart.table, numbers: chart.numbers } : null, now, revisions);
  return foldMore(sourceTrail(fillDigest(render(t.md, `docs/digest/${date}.md`), t.spans)));   // session 1449: the source trail as a hover
}

/** Session 2703 (the v2 Digest, rulings items 5 and 14: fold, do not cut): the "More" section, from its heading to the
 *  next h2, is drawn closed, a details element the reader opens; an issue without it is returned as it was. */
/** Session 1449: a Roundup's page: rendered, the source trail as a hover, the opening number not printed twice among
 *  the five numbers, the fold (session 2704). */
export function renderRoundup(md: string, repoPath: string): string {
  // session 1989 (faults file row 94): a held grid's prices in a stored Roundup's table are held on the page
  return foldMore(dedupeOpening(sourceTrail(render(holdRoundupGrids(md), repoPath))));
}

export function foldMore(html: string): string {
  const head = /<h2 id="more">More<\/h2>\n?/.exec(html);
  if (!head) return html;
  const rest = html.slice(head.index + head[0].length);
  const next = rest.search(/<h2[ >]/);
  const body = next < 0 ? rest : rest.slice(0, next);
  return html.slice(0, head.index)
    + `<details class="digest-more" data-digest-fold="more"><summary>More: the rest of the top ten, the sectors, AI and power, and the numbers in full</summary>\n${body}</details>\n`
    + (next < 0 ? "" : rest.slice(next));
}
