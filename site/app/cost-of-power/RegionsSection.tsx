// Energy Research Warehouse (ERW) site, chain 780 (session 11600, 28 November 2026): "Where the next gigawatts can
// go", a section of the All grids tab of /cost-of-power (Samuel's ruling of 22 October 2026: the siting question lives
// on this tab). One table of every place, a row a place and a column a count; a place opened shows its own file; two
// places stand side by side as A and B; the rows shown download as a CSV. It reads exactly the files of
// docs/state/page_files_siting_regions.md (app/cost-of-power/regionsdata.ts) and computes nothing: every figure is
// the file's own and carries its key into the file (pf|..., lib/pagefile.ts), which scripts/check-values.mjs
// recomputes from the same file.
//
// No score, no rank, no advice, and no colour that says good or bad: the reader sorts and filters, and the order is
// the column's. A count's period and source are in its hover (the column's head, or the cell's own where it differs).
// A count held for a license is drawn blank with "license needed" on hover; one not shown for another reason says
// the reason's kind in a word, with the reason on hover. A count whose source table the site itself holds for a
// license is drawn blank whatever the file carries (lib/license.ts), so no held figure reaches the page through
// these files. The tab's own parts are untouched: this file is mounted by one line of AllGridsView.tsx.
import type { ReactNode } from "react";
import { InlineSpark } from "@/components/InlineSpark";
import { Num } from "@/components/Num";
import { SiteLink } from "@/components/SiteLink";
import { Blank, Tip } from "@/components/largeload/parts";
import { licenseByGrid, licenseByRow, licenseHeldRow } from "@/lib/license";
import { pfKey, type Segment } from "@/lib/pagefile";
import { loadPlace, loadRegions, placePath } from "./regionsdata";
import { AB_ANCHOR, ANCHOR, KINDS, KIND_PLURAL, KIND_SHORT, KIND_TIP, KIND_WORDS, LICENSE_NEEDED, NAME_SORT, PLACE_ANCHOR, TABLE_FILE, choiceOf, colIndex, colsDrawn, columnAbout, columnSources, defaultCols, figure, heldKind, heldWhy,
  monthWords, periodClock, periodWords, publishersOf, columnNote, refHubWords, seasonWords, readCell, rowsShown, ruleHref, sameAbout, sortChange, sortWords, sourceWords, srHref, tableCsv, trendPoints, unitWords, utcWords, withUnit, yearBefore, yearPoints,
  type About, type Cell, type Choice, type IndexFile, type Kind, type Place, type PlaceFile, type Source, type TableFile, type TableRow } from "./regions";
import { FrameToStart, RegionsChoices } from "./RegionsChoices";
import { RegionsDownload } from "./RegionsDownload";
import { repoHref } from "@/lib/repolinks";   // chain 800, session 13012 (P8)

export const REGIONS_TITLE = "Where the next gigawatts can go";
/** Chain 1010, Part 2 (SIT-17): under the title. The owner's list went on to count the loads waiting for a study in
 * Texas; no file of the page and no table held states that count, so it is not printed. */
export const REGIONS_STUDY_WORDS = "None of these says that a gigawatt can connect at a place. That takes a study.";
type Q = Record<string, string | undefined>;
type Sources = Record<string, Source>;

/** Whether the site holds a count's source table for a license, whatever the file says of the count. A table held by
 *  row reaches a file through its public rows only; one held by grid is asked for the place's own hub. */
function siteHolds(table: string | null | undefined, entity: string | null): boolean {
  if (!table) return false;
  if (licenseByRow(table)) return false;
  if (licenseByGrid(table)) return entity ? licenseHeldRow(table, entity) : false;
  return licenseHeldRow(table, null);
}
const siteHoldWords = (table: string) => `${LICENSE_NEEDED}: the site holds ${table} for a license (docs/licenses.md), so the figure this file carries is not drawn`;
/** The table as the section may use it: every cell whose source table the site holds for a license is made a held
 *  cell, its figure taken out, before anything reads it. A cell's blank alone left its figure in the file the sort and
 *  the CSV read: sorted by a held column, the rows took the held figures' order, and the CSV printed them (session
 *  11415, the audit of 28 November 2026, finding 2). On the files of 28 November no cell is such a cell, so nothing a
 *  reader sees moves. */
export function shownTable(table: TableFile, index: IndexFile): TableFile {
  const refOf = new Map(index.places.map((p) => [p.id, p.ref_hub ?? null] as const));
  const rows = table.rows.map((row) => {
    let cell: Record<string, { period: string | null; src: string | null; held: string | null }> | undefined;
    const v = row.v.map((x, ci) => {
      const own = row.cell?.[String(ci)];
      if (own?.held || x === null) return x;
      const src = own?.src ?? table.columns[ci]?.src ?? null;
      const source = src ? table.sources[src]?.table ?? null : null;
      if (!siteHolds(source, refOf.get(row.id) ?? null)) return x;
      cell = { ...(cell ?? row.cell ?? {}), [String(ci)]: { period: own?.period ?? table.columns[ci]?.period ?? null, src, held: siteHoldWords(source as string) } };
      return null;
    });
    return cell ? { ...row, v, cell } : row;
  });
  return { ...table, rows };
}
const isCell = (x: unknown): x is Cell => !!x && typeof x === "object" && !Array.isArray(x) && "v" in (x as object) && "held" in (x as object);
// chain 800, session 13012 (P8, Samuel's word of 5 December 2026: no repository link in a reviewer's view): a source whose
// address is the repository's (a derived table's method note on GitHub) goes to the note's page on this site, for every
// reader, or is its words alone (lib/repolinks.ts repoHref); the page is drawn for each request but this section knows
// no reader, and the site's own note is the same words
const safeUrl = (u: unknown): string | null => (typeof u === "string" && /^https?:\/\/[^\s"<>]+$/.test(u) ? repoHref(u) : null);
const text = (x: unknown): string => (typeof x === "string" ? x : typeof x === "number" ? String(x) : "");
const list = (x: unknown): Record<string, unknown>[] => (Array.isArray(x) ? x.filter((r): r is Record<string, unknown> => !!r && typeof r === "object") : []);

/** A count that is not shown: blank with "license needed" on hover, or the reason's kind in a word with the reason on hover. */
function Held({ held, what, table, said }: { held: string | null; what: string; table?: string | null; said?: boolean }) {
  const kind = heldKind(held);
  // `said`: in a line of words (a section held whole, a list held) the words "license needed" are written, as the
  // site writes them where a part of a page is held (components/NoData.tsx, Num's held figure): a blank after a
  // heading read as nothing drawn (seen at 390 px: "Price", an empty line, "Congestion", an empty line). The mark the
  // site's held figures carry stays, so the value check passes it by and a test counts it. A count's cell stays blank.
  if (kind === LICENSE_NEEDED && said) return <Tip tip={heldWhy(held)} data={{ "license-held": table || "siting_regions", "sr-held": kind }}>{kind}</Tip>;
  if (kind === LICENSE_NEEDED) return <Blank tip={heldWhy(held)} table={table || "siting_regions"} what={what} />;
  return <Tip tip={heldWhy(held)} data={{ "sr-held": kind }}>{kind}</Tip>;
}
/** A figure with its key into its file, written as its unit is written (regions.ts, `figure`). */
const Fig = ({ file, path, v, unit }: { file: string; path: Segment[]; v: number; unit?: string | null }) => <Num check={pfKey(file, path)} raw={v}>{figure(v, unit)}</Num>;

/** A count's small trend: its last 24 whole months as the file holds them (the shared inline chart; a month's figure
 *  under the mouse). Fewer than two months held: nothing is drawn. */
function TrendLine({ c, what }: { c: Cell; what: string }) {
  const pts = trendPoints(c.trend);
  if (pts.length < 2) return null;
  const u = unitWords(c.unit);
  const month = (p: { t: string }) => monthWords(p.t.slice(0, 7));
  const first = pts[0], last = pts[pts.length - 1];
  const lo = pts.reduce((a, p) => (p.v < a.v ? p : a), first), hi = pts.reduce((a, p) => (p.v > a.v ? p : a), first);
  // the line answers the mouse a month at a time (the shared chart's own titles); a finger and the keyboard open
  // these words: the first and the last month and the lowest and the highest, each as the file holds it
  // the five whole calendar years the file carries beside the months (the contract's dated line of 28 November 2026,
  // "five years"): each year's figure by the cell's own arithmetic; a year the file holds too little of is named as
  // not held, never filled
  const yrs = yearPoints(c.years);
  const years = yrs.held.length ? ` Whole years: ${yrs.held.map((p) => `${figure(p.v, c.unit)} in ${p.y}`).join(", ")}${yrs.none.length ? ` (${yrs.none.join(", ")} not held)` : ""}${c.unit === "USD/MWh" ? "; each year's own dollars, not adjusted for inflation" : ""}.` : "";
  // the first and the last month are 23 months apart and so different months of the year: their gap holds the season,
  // which a reader would take for a trend (finding 4 of the audit of 28 November 2026: in 61 of the 132 trends of the
  // files of 28 November the gap is at least twice the change over the same month a year before)
  const season = seasonWords(first.t, last.t);
  // the same month a year before the last, named beside it, so the two named months that differ by season are not the only
  // pair a reader has (decided by chain 795 on 29 November 2026, the same finding)
  const yb = yearBefore(pts);
  const ybWords = yb ? ` (${figure(yb.v, c.unit)} in ${month(yb)}, the same month a year before)` : "";
  const said = `${what} by month${u ? `, ${u}` : ""}: ${figure(first.v, c.unit)} in ${month(first)}, ${figure(last.v, c.unit)} in ${month(last)}${ybWords}; the lowest month ${figure(lo.v, c.unit)} (${month(lo)}), the highest ${figure(hi.v, c.unit)} (${month(hi)}). ${pts.length} of ${c.trend?.months.length ?? pts.length} months held.${season}${years}`;
  return (
    // its own least width (the line's 96 px and its edge): the shared hover's wrapper is "no wider than its cell", which
    // a table reads as no width at all, and the line then ran over the next column's figure (seen at 390 px)
    <span className="ml-2 inline-block min-w-[100px] align-middle" data-sr-trend="months" data-sr-trend-points={pts.length} data-sr-years={yrs.held.length}>
      <Tip tip={said} plain>
        <span className="inline-block bg-white p-0.5">
          <InlineSpark values={pts} label={`${what} by month${u ? `, ${u}` : ""}, ${month(first)} to ${month(last)}`} width={96} height={22} />
        </span>
      </Tip>
    </span>
  );
}
/** A count of a place's file, as the contract writes one: the figure with its unit and its small trend where the file
 *  carries one, or why it is not shown. `otherwise`: the reason when the file holds no cell here at all. */
function CellView({ c, file, path, what, sources, entity, unit = true, otherwise = null }: { c: unknown; file: string; path: Segment[]; what: string; sources: Sources; entity: string | null; unit?: boolean; otherwise?: string | null }) {
  if (!isCell(c)) return <Held held={otherwise} what={what} />;
  const table = c.src ? sources[c.src]?.table ?? null : null;
  const held = c.held ?? (c.v === null || c.v === "" ? heldWhy(null) : siteHolds(table, entity) ? siteHoldWords(table as string) : null);
  if (held) return <Held held={held} what={what} table={table} />;
  const u = unit ? unitWords(c.unit) : "";
  if (typeof c.v === "number" && Number.isFinite(c.v)) return <><Fig file={file} path={[...path, "v"]} v={c.v} unit={c.unit} />{u ? <span className="ml-1 font-sans text-xs">{u}</span> : null}<TrendLine c={c} what={what} /></>;
  return <span>{utcWords(String(c.v))}</span>;
}
/** The words of a count's hover: what it is, the span it covers, and where it comes from. */
const about = (label: string, unit: string | null | undefined, period: string | null | undefined, sources: Sources, src: string | null | undefined): string =>
  [`${withUnit(label, unit)}.`, period ? `Period: ${periodWords(period)}${periodClock(period)}.` : "", sourceWords(sources, src)].filter(Boolean).join(" ");
/** A hover's words with the way to their source: a link to the publisher's own report where the file gives its address
 *  (one a source; for a table of several publishers, the place's own operator's), then anything said after it. */
const withLink = (said: string, sources: Sources, src: string | null | undefined, more?: string): ReactNode => {
  const u = safeUrl(src ? sources[src]?.url : null);
  return <>{said}{u ? <> <a href={u} rel="noopener" className="underline" data-sr-source-url={src ?? ""}>Open its source</a>.</> : null}{more ? <> {more}</> : null}</>;
};

/** What a count's hover says of its period and its source, in the table's head and in A and B. A column whose figures
 *  come from one source says it, with its link. A column of several sources (a price: one operator a place) names no
 *  one of them as its own: its hover lists the publishers, and every figure says its source in a hover of its own
 *  (`of.src` null, so no cell's source is "the column's"). Seen at 390 px on the files of 28 November: the price
 *  column's hover gave CAISO as the publisher, with a link to CAISO's report, over every operator's figures. */
function colAbout(table: TableFile, ci: number): { of: About; srcs: string[]; tip: (more?: string) => ReactNode } {
  const col = table.columns[ci], srcs = columnSources(table, ci), base = columnAbout(table, ci);
  // where a price is read, its clock and its dollars; that the queue is of generators (finding 3 of the audit)
  const note = columnNote(col);
  const said = (s: string) => (note ? `${s} ${note}` : s);
  if (srcs.length <= 1) return { of: base, srcs, tip: (more) => withLink(said(about(col.label, col.unit, base.period, table.sources, base.src)), table.sources, base.src, more) };
  const who = publishersOf(table.sources, srcs);
  return { of: { period: base.period, src: null }, srcs, tip: (more) => <>{said(about(col.label, col.unit, base.period, table.sources, null))} Sources: {who.length ? `${who.join(", ")}, ` : ""}one a place; each figure&apos;s own source is in its hover.{more ? <> {more}</> : null}</> };
}

// ---- the table of every place ---------------------------------------------------------------------------------------

function TableCell({ table, row, ci, place, of }: { table: TableFile; row: TableRow; ci: number; place: Place | undefined; of: About }) {
  const col = table.columns[ci], r = readCell(table, row, ci);
  const source = r.src ? table.sources[r.src]?.table ?? null : null;
  // a price's own hover names the hub it is read at (finding 3 of the audit): the table's row names a place, not a hub
  const hub = col.section === "price" || col.section === "congestion" ? refHubWords(place?.ref_hub) : null;
  const what = `${col.label}, ${row.name}`, whatAt = hub ? `${what}, at the ${hub}` : what;
  const held = r.held ?? (siteHolds(source, place?.ref_hub ?? null) ? siteHoldWords(source as string) : null);
  if (held) return <Held held={held} what={what} table={source} />;
  const body = r.v !== null ? <Fig file={TABLE_FILE} path={["rows", { id: row.id }, "v", ci]} v={r.v} unit={col.unit} /> : <span>{utcWords(r.words ?? "")}</span>;
  // a cell whose period or source is not the one its column's hover gives says its own in a hover of its own
  return sameAbout({ period: r.period, src: r.src }, of) ? body : <Tip tip={withLink(about(whatAt, col.unit, r.period, table.sources, r.src), table.sources, r.src)} plain data={{ "sr-own": "1" }}>{body}</Tip>;
}

function PlacesTable({ q, c, table, index }: { q: Q; c: Choice; table: TableFile; index: IndexFile }) {
  const rows = rowsShown(table, c), chosen = colsDrawn(table, c);
  // session 30049 (row C990-50): a column held for every place drawn is said once under the table, not in every cell. The CSV keeps it,
  // and a reader who chose the columns gets the ones chosen
  const allHeld = (col: TableFile["columns"][number]) => rows.length > 0 && rows.every((r) => !!readCell(table, r, colIndex(table, col.key)).held?.includes(LICENSE_NEEDED));
  const blank = c.cols.join() === defaultCols(table.columns).join() ? chosen.filter((col) => col.key !== c.sort && allHeld(col)) : [];
  const cols = chosen.filter((col) => !blank.includes(col));
  const sectionTitle = (id: string) => index.sections.find((s) => s.id === id)?.title ?? id;
  const placeOf = (id: string) => index.places.find((p) => p.id === id);
  const aboutOf = new Map(cols.map((col) => [col.key, colAbout(table, colIndex(table, col.key))]));
  return (
    <>
    <div className="overflow-x-auto" role="region" aria-label={`${REGIONS_TITLE}: every place`} tabIndex={0} data-sr-table={`${rows.length}|${cols.length}`}>
      <table className="w-full border-collapse text-left text-sm tabular-nums">
        <caption className="sr-only">Every place side by side, a row a place and a column a count, each as its publisher printed it</caption>
        <thead>
          <tr className="border-b border-ink align-bottom text-xs">
            {/* the first column stays in place while the rest scrolls (app/tokens.css): on a phone it is kept narrow, so a
                column of figures can be read beside it (seen at 390 px: at 13rem it took 208 of the frame's 358 px) */}
            <th scope="col" className="min-w-36 px-2 py-1.5 font-normal sm:min-w-52" aria-sort={c.sort === NAME_SORT ? (c.dir === "asc" ? "ascending" : "descending") : "none"}>
              <SiteLink href={srHref(q, sortChange(c, NAME_SORT), null)} scroll={false} gate="plain" className="inline-block py-1 underline decoration-dotted" data-sr-sort={NAME_SORT}>Place{c.sort === NAME_SORT && c.dir === "desc" ? " (turned round)" : ""}</SiteLink>
            </th>
            {cols.map((col) => {
              const on = c.sort === col.key;
              return (
                <th key={col.key} scope="col" className="px-2 py-1.5 text-right font-normal" aria-sort={on ? (c.dir === "asc" ? "ascending" : "descending") : "none"} data-sr-col={col.key}>
                  <span className="block">{sectionTitle(col.section)}</span>
                  <SiteLink href={srHref(q, sortChange(c, col.key), null)} scroll={false} gate="plain" className="inline-block py-1 font-semibold underline decoration-dotted" data-sr-sort={col.key}>
                    {col.label}{on ? (c.dir === "desc" ? " (largest first)" : " (smallest first)") : ""}
                  </SiteLink>
                  <span className="block"><Tip tip={aboutOf.get(col.key)?.tip("Press the column's name to sort by it; again to turn the order round.")} data={{ "sr-about": col.key, "sr-sources": String(aboutOf.get(col.key)?.srcs.length ?? 0) }}>{unitWords(col.unit) || "count"}</Tip></span>
                </th>
              );
            })}
          </tr>
        </thead>
        <tbody>
          {rows.map((r) => (
            <tr key={r.id} className={`border-b border-rule align-top ${c.open === r.id ? "bg-paper" : ""}`} data-sr-row={r.id} data-sr-kind-of={r.kind}>
              <th scope="row" className="px-2 py-1 text-left font-normal">
                {/* one line a place where the name is short: its name (opens its file), its kind in a word, and A and B */}
                <span className="flex flex-wrap items-center gap-x-2">
                  <SiteLink href={srHref(q, { sropen: c.open === r.id ? null : r.id }, c.open === r.id ? ANCHOR : PLACE_ANCHOR)} gate="plain" className="inline-block py-0.5 underline decoration-dotted" aria-expanded={c.open === r.id} data-sr-open={r.id}>{r.name}</SiteLink>
                  <span className="whitespace-nowrap text-xs">
                    {KIND_SHORT[r.kind] ?? r.kind}
                    <SiteLink href={srHref(q, { sra: c.a === r.id ? null : r.id, ...(c.b === r.id ? { srb: null } : {}) }, AB_ANCHOR)} gate="plain" aria-label={`${c.a === r.id ? "Take" : "Set"} ${r.name} as A`} aria-current={c.a === r.id ? "true" : undefined}
                      className={`ml-2 inline-block min-w-6 border px-1 py-1 text-center no-underline ${c.a === r.id ? "border-ink font-semibold" : "border-rule"}`} data-sr-set="a">A</SiteLink>
                    <SiteLink href={srHref(q, { srb: c.b === r.id ? null : r.id, ...(c.a === r.id ? { sra: null } : {}) }, AB_ANCHOR)} gate="plain" aria-label={`${c.b === r.id ? "Take" : "Set"} ${r.name} as B`} aria-current={c.b === r.id ? "true" : undefined}
                      className={`ml-1 inline-block min-w-6 border px-1 py-1 text-center no-underline ${c.b === r.id ? "border-ink font-semibold" : "border-rule"}`} data-sr-set="b">B</SiteLink>
                  </span>
                </span>
              </th>
              {cols.map((col) => <td key={col.key} className="px-2 py-1.5 text-right" data-sr-cell={col.key}><TableCell table={table} row={r} ci={colIndex(table, col.key)} place={placeOf(r.id)} of={aboutOf.get(col.key)?.of as About} /></td>)}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
    {blank.length ? <p className="mt-2 max-w-3xl text-sm" data-sr-cols-held={blank.map((col) => col.key).join(",")}>Not drawn, {LICENSE_NEEDED} for every place shown: {blank.map((col) => `${sectionTitle(col.section)} (${col.label.toLowerCase()})`).join("; ")}.</p> : null}
    </>
  );
}

// ---- A and B, side by side ------------------------------------------------------------------------------------------

function AbPanel({ q, c, table, index }: { q: Q; c: Choice; table: TableFile; index: IndexFile }) {
  const slots = ([["a", c.a], ["b", c.b]] as const).map(([k, id]) => ({ k, row: id ? table.rows.find((r) => r.id === id) : undefined, place: id ? index.places.find((p) => p.id === id) : undefined }));
  const name = (s: (typeof slots)[number]) => s.row?.name ?? "none chosen";
  return (
    <section id={AB_ANCHOR} className="mb-6 max-w-4xl border border-rule bg-white px-4 py-3 text-sm" aria-label="A and B, side by side" data-sr-ab={`${c.a ?? ""}|${c.b ?? ""}`}>
      <h3 className="font-serif text-lg">A and B, side by side: {name(slots[0])} and {name(slots[1])}
        <SiteLink href={srHref(q, { sra: null, srb: null })} gate="plain" className="ml-2 inline-block py-1 font-sans text-xs underline">Clear A and B</SiteLink></h3>
      <div className="mt-2 overflow-x-auto" role="region" aria-label="A and B, every count" tabIndex={0}>
        <table className="w-full border-collapse text-left text-sm tabular-nums">
          <caption className="sr-only">Every count of the table for the two places chosen, A beside B</caption>
          <thead>
            <tr className="border-b border-ink text-xs">
              <th scope="col" className="px-2 py-1.5 font-normal">Count</th>
              {slots.map((s) => (
                <th key={s.k} scope="col" className="px-2 py-1.5 text-right font-normal" data-sr-ab-head={s.k}>
                  {s.k.toUpperCase()}: {s.row ? <SiteLink href={srHref(q, { sropen: s.row.id }, PLACE_ANCHOR)} gate="plain" className="inline-block py-1 underline decoration-dotted">{s.row.name}</SiteLink> : "none chosen"}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {index.sections.flatMap((sec) => table.columns.map((col, ci) => ({ col, ci, a: colAbout(table, ci) })).filter((x) => x.col.section === sec.id).map(({ col, ci, a }, i) => (
              <tr key={col.key} className="border-b border-rule align-top" data-sr-ab-row={col.key}>
                <th scope="row" className="px-2 py-1.5 text-left font-normal">
                  {i === 0 ? <span className="block text-xs font-semibold">{sec.title}</span> : null}
                  <Tip tip={a.tip()}>{withUnit(col.label, col.unit)}</Tip>
                </th>
                {slots.map((s) => <td key={s.k} className="px-2 py-1.5 text-right" data-sr-ab-cell={s.k}>{s.row ? <TableCell table={table} row={s.row} ci={ci} place={s.place} of={a.of} /> : null}</td>)}
              </tr>
            )))}
          </tbody>
        </table>
      </div>
    </section>
  );
}

// ---- a place opened: its own file ------------------------------------------------------------------------------------

const th = "px-2 py-1 font-normal", td = "px-2 py-1";
/** A small table of one of a place's lists. `cols`: a head and what a row draws under it. */
/** `wide`: a column of a document's words; `name`: a column of long names. On a phone each keeps a least width, so a
 *  row is a few lines tall and the list scrolls sideways inside its frame, as it already did: at the frame's 358 px a
 *  column of words was 75 px wide, a row ten lines tall, and PJM's panel 8,103 px (seen at 390 px).
 *  Since a row's first cell stays in place (below), the widths are those that fit a phone's frame together: the frame
 *  is 326 px inside the panel; a name's cell 7 rem and its padding (128 px) leaves 198 px in view, and a column of
 *  words 11 rem and its padding (192 px) is seen whole in it. The row header's own width is set on a block inside
 *  it: the site's rule for a row header (5.5 em, app/tokens.css) outranks a width class on the cell itself.
 *  A row's long name is 7 rem on a phone and breaks anywhere within it: a constraint's name is an operator's code
 *  with no place to break ("22208_EL CAJON_69.0_22408_LOSCOCHS_69.0_BR_1 _1"), 304 px wide, and kept in place it
 *  left 20 px of the frame for its figures (measured in the eleventh build). */
const WIDE = "min-w-44 sm:min-w-0", NAME = "min-w-40 sm:min-w-0", HEAD_NAME = "block w-28 [overflow-wrap:anywhere] sm:w-auto sm:[overflow-wrap:normal]";
function Rows({ caption, head, rows, mark, about: source }: { caption: string; head: { label: string; right?: boolean; tip?: ReactNode; wide?: boolean; name?: boolean }[]; rows: { key: string; cells: ReactNode[] }[]; mark: string; about?: ReactNode }) {
  if (!rows.length) return null;
  return (
    <div className="mt-2 overflow-x-auto" role="region" aria-label={caption} tabIndex={0} data-sr-list={mark} data-sr-list-rows={rows.length}>
      <table className="w-full border-collapse text-left text-sm tabular-nums">
        <caption className="pb-1 text-left text-xs font-semibold">{caption}{source ? <span className="ml-2 font-normal"><Tip tip={source} data={{ "sr-list-source": mark }}>source</Tip></span> : null}</caption>
        <thead><tr className="border-b border-ink text-xs">{head.map((h) => <th key={h.label} scope="col" className={`${th} ${h.right ? "text-right" : ""}`}>{h.tip ? <Tip tip={h.tip}>{h.label}</Tip> : h.label}</th>)}</tr></thead>
        {/* a figure's cell keeps to one line, so a figure and its small trend stand side by side and the table scrolls
            inside its frame on a phone (seen at 390 px: a trend ran over the next column) */}
        {/* a row's first cell is its header: the site keeps a table's first column in place while the rest scrolls
            (app/tokens.css), so on a phone a row keeps its name beside its figures (seen at 390 px: with the frame
            scrolled to a hub's figures, the hub's name was out of view and only "day-ahead" told the rows apart) */}
        <tbody>{rows.map((r) => <tr key={r.key} className="border-b border-rule align-top">{r.cells.map((cell, i) => (i === 0
          ? <th key={i} scope="row" className={`${td} text-left font-normal`} data-sr-row-head="1">{head[0]?.name ? <span className={HEAD_NAME}>{cell}</span> : cell}</th>
          : <td key={i} className={[td, head[i]?.right ? "whitespace-nowrap text-right" : "", head[i]?.wide ? WIDE : head[i]?.name ? NAME : ""].filter(Boolean).join(" ")} data-sr-wide={head[i]?.wide ? "1" : undefined}>{cell}</td>))}</tr>)}</tbody>
      </table>
    </div>
  );
}
const num = (file: string, path: Segment[], v: unknown, unit?: string): ReactNode => (typeof v === "number" && Number.isFinite(v) ? <Fig file={file} path={path} v={v} unit={unit} /> : null);
const words = (v: unknown): ReactNode => (text(v) ? text(v) : null);
/** A fuel as a reader reads it: the builder names some by their key ("natural_gas"). */
const fuelWords = (v: unknown): ReactNode => { const s = text(v).replace(/_/g, " "); return s ? s.charAt(0).toUpperCase() + s.slice(1) : null; };
const link = (label: unknown, url: unknown, mark: string): ReactNode => { const u = safeUrl(url); return u ? <a href={u} rel="noopener" className="inline-block py-0.5" data-sr-source={mark}>{text(label) || "the source"}</a> : words(label); };
/** A document's words in a table's cell: cut at a word when long, the whole on hover (as the tab's rules table cuts them). */
const cut = (v: unknown): ReactNode => { const s = text(v); if (!s) return null; return s.length > 96 ? <Tip tip={s} plain>{`${s.slice(0, 94).replace(/\s+\S*$/, "")}...`}</Tip> : s; };

function PlaceSection({ q, id, title, place, file, counts, entity }: { q: Q; id: string; title: string; place: PlaceFile; file: string; counts: { key: string; label: string; unit: string }[]; entity: string | null }) {
  const sec = place.sections[id];
  const S = place.sources ?? {};
  const base: Segment[] = ["sections", id];
  if (!sec) return null;
  const head = <h4 className="font-semibold">{title}</h4>;
  if (sec.status && sec.status !== "shown") {
    return <div className="border-t border-rule py-2" data-sr-section={id} data-sr-section-state="not-shown">{head}<p className="mt-1"><Held held={sec.status} what={title} said /></p></div>;
  }
  const label = (key: string) => counts.find((x) => x.key === key)?.label ?? key.replace(/_/g, " ");
  // every count the section holds as a cell of its own, the index's counts first and in its order
  const own = [...counts.map((x) => x.key), ...Object.keys(sec)].filter((k, i, all) => all.indexOf(k) === i && isCell(sec[k]));
  const tipOf = (c: Cell, what: string): ReactNode => withLink(about(what, c.unit, c.period, S, c.src), S, c.src);
  const cellAt = (c: unknown, path: Segment[], what: string, unit = true, otherwise: string | null = null) => <CellView c={c} file={file} path={path} what={what} sources={S} entity={entity} unit={unit} otherwise={otherwise} />;
  const srcOf = (key: string): ReactNode => { const k = text(sec[key]) || null, said = sourceWords(S, k); return said ? withLink(said, S, k) : undefined; };
  let extra: ReactNode = null;
  if (id === "price") {
    const hubs = list(sec.hubs);
    // a hub the file lists with a status of its own and no figures (an operator held whole) gives that status as each cell's reason
    const why = (h: Record<string, unknown>) => (text(h.status) && h.status !== "shown" ? text(h.status) : null);
    extra = <Rows mark="price.hubs" caption="Each hub's hourly prices"
      head={[{ label: "Hub" }, { label: "Market" }, { label: "Mean, USD/MWh", right: true }, { label: "95th percentile, USD/MWh", right: true }, { label: "Hours above USD 100", right: true }, { label: "Hours below zero", right: true }, { label: "Hours held", right: true, tip: isCell(hubs[0]?.hours) ? tipOf(hubs[0].hours as Cell, "Hours held") : undefined }]}
      rows={hubs.map((h, i) => ({ key: `${text(h.hub_id)}|${text(h.market)}|${i}`, cells: [words(h.hub) ?? words(h.hub_id), words(h.market),
        ...(["mean", "p95", "hours_over_100", "hours_below_0", "hours"] as const).map((k) => cellAt(h[k], [...base, "hubs", i, k], `${text(h.hub) || "the hub"}, ${text(h.market)}, ${label(k)}`, false, why(h)))] }))} />;
  } else if (id === "congestion") {
    const hubs = list(sec.hubs);
    // the files name a hub in words in the price list and by its code here (data request 590): where the same file's
    // price list holds the hub under the same id, its name there is written, with the code beside it; else the code
    const named = new Map(list(place.sections.price?.hubs).map((h) => [text(h.hub_id), text(h.hub)] as const).filter(([k, v]) => k && v));
    const hubSaid = (h: Record<string, unknown>) => named.get(text(h.hub_id)) || text(h.hub) || text(h.hub_id);
    // the files of 14:10 UTC (the answer to request 590) name the hub in words and carry its code beside (`code`); the
    // code is that, or, in the earlier files, the hub's own words where they are the code
    const hubName = (h: Record<string, unknown>): ReactNode => { const said = hubSaid(h), code = text(h.code) || text(h.hub); return said && code && said !== code ? <>{said} <span className="text-xs">({code})</span></> : words(said); };
    const top = (key: "top_by_hours" | "top_by_cost", caption: string) => {
      const rows = list(sec[key]);
      return <Rows mark={`congestion.${key}`} caption={caption}
        head={[{ label: "Constraint, as the operator names it", name: true, tip: withLink([sec.top_period ? `Period: ${periodWords(text(sec.top_period))}.` : "", sourceWords(S, text(sec.top_src) || null)].filter(Boolean).join(" ") || "The operator's own name of the constraint.", S, text(sec.top_src) || null) }, { label: "Contingency" }, { label: "Hours bound", right: true }, { label: "Cost, USD/MWh times hours", right: true }, { label: "Mean, USD/MWh", right: true }]}
        rows={rows.map((r, i) => ({ key: `${i}`, cells: [words(r.name), words(r.contingency), num(file, [...base, key, i, "hours"], r.hours, "hours"), num(file, [...base, key, i, "cost"], r.cost, "USD/MWh"), num(file, [...base, key, i, "abs_mean"], r.abs_mean, "USD/MWh")] }))} />;
    };
    extra = <>
      <Rows mark="congestion.hubs" caption="Congestion in each hub's price" head={[{ label: "Hub" }, { label: "Share of the price, %", right: true }, { label: "Mean congestion part, USD/MWh", right: true }]}
        rows={hubs.map((h, i) => ({ key: `${text(h.hub_id)}|${i}`, cells: [hubName(h), cellAt(h.congestion_share_pct, [...base, "hubs", i, "congestion_share_pct"], `${hubSaid(h)}, share of the price that was congestion`, false), cellAt(h.congestion_mean, [...base, "hubs", i, "congestion_mean"], `${hubSaid(h)}, mean congestion part of the price`, false)] }))} />
      {typeof sec.top_held === "string" && sec.top_held ? <p className="mt-1">The constraints that bound most: <Held held={sec.top_held} what="The constraints that bound most" said /></p> : <>{top("top_by_hours", "The ten constraints that bound for the most hours")}{top("top_by_cost", "The ten constraints with the highest cost")}</>}
    </>;
  } else if (id === "queue") {
    const fuels = list(sec.by_fuel);
    extra = <Rows mark="queue.by_fuel" caption="Active requests by fuel" head={[{ label: "Fuel, as Berkeley Lab names it" }, { label: "Active, MW", right: true }, { label: "Active requests", right: true }]}
      rows={fuels.map((f, i) => ({ key: `${text(f.fuel)}|${i}`, cells: [fuelWords(f.fuel), cellAt(f.active_mw, [...base, "by_fuel", i, "active_mw"], `${text(f.fuel)}, active megawatts`, false), cellAt(f.active_projects, [...base, "by_fuel", i, "active_projects"], `${text(f.fuel)}, active requests`, false)] }))} />;
  } else if (id === "large_load") {
    const rules = list(sec.rules), totals = list(sec.queue_totals), laws = list(sec.laws);
    const states = Array.isArray(sec.states) ? (sec.states as unknown[]).filter((s): s is string => typeof s === "string") : [];
    const totalsMw = totals.some((r) => typeof r.mw === "number" && Number.isFinite(r.mw));
    // a rule opens its source: its own document where the row carries an address, else the tab's own rule of the same
    // id (the rules table under this section draws it whole, with its document and each value's cite)
    const ruleName = (r: Record<string, unknown>): ReactNode => (safeUrl(r.source_url) ? link(r.utility, r.source_url, "rule")
      : text(r.id) ? <SiteLink href={ruleHref(q, text(r.id))} gate="plain" className="inline-block py-0.5 underline decoration-dotted" data-sr-rule={text(r.id)}>{text(r.utility) || text(r.id)}</SiteLink> : words(r.utility));
    const threshold = (r: Record<string, unknown>, i: number): ReactNode => {
      const n = num(file, [...base, "rules", i, "threshold_mw"], r.threshold_mw), said = text(r.threshold_text);
      // a rule with no megawatt figure gives its document's words: they wrap in a width of their own (the figures'
      // column keeps to one line, and the words stood on one line of up to 96 characters: the column was 814 px wide)
      return n && said ? <Tip tip={`As the rule's document prints it: ${said}`} plain data={{ "sr-threshold": "1" }}>{n}</Tip> : n ?? (said ? <span className="inline-block w-44 whitespace-normal text-left font-sans sm:w-64" data-sr-threshold-words="1">{cut(said)}</span> : null);
    };
    extra = <>
      {states.length ? <p className="mt-1" data-sr-states={states.length}>The states it reaches: {states.join(", ")}.</p> : null}
      <Rows mark="large_load.rules" caption="The large-load rules of its utilities, each as its document prints it" about={srcOf("rules_src")}
        head={[{ label: "Utility: opens its rule", name: true }, { label: "State" }, { label: "Status" }, { label: "Smallest load, MW", right: true }, { label: "Contract term", wide: true }, { label: "Collateral", wide: true }, { label: "Exit fee", wide: true }, { label: "Study timeline", wide: true }]}
        rows={rules.map((r, i) => ({ key: `${text(r.id)}|${i}`, cells: [ruleName(r), words(r.state), words(r.status), threshold(r, i), cut(r.contract_term), cut(r.collateral), cut(r.exit_fee), cut(r.study_timeline)] }))} />
      {/* the megawatt column is drawn only where a row holds a figure: the documents print sizes as phrases, and the
          files of 28 November carry none, so the column stood empty beside "As printed" */}
      <Rows mark="large_load.queue_totals" caption="Large-load requests its utilities have stated, each as printed" about={srcOf("queue_totals_src")}
        head={[{ label: "Utility: opens its document", name: true }, { label: "State" }, { label: "Date" }, ...(totalsMw ? [{ label: "MW", right: true }] : []), { label: "As printed", wide: true }]}
        rows={totals.map((r, i) => ({ key: `${i}`, cells: [link(r.utility, r.source_url, "queue-total"), words(r.state), words(r.date), ...(totalsMw ? [num(file, [...base, "queue_totals", i, "mw"], r.mw)] : []), cut(r.figure)] }))} />
      <Rows mark="large_load.laws" caption="State laws and bills on large loads, in the states it reaches" about={srcOf("laws_src")} head={[{ label: "State" }, { label: "Bill", name: true }, { label: "Status" }, { label: "Title", wide: true }]}
        rows={laws.map((r, i) => ({ key: `${i}`, cells: [words(r.state), words(r.bill), words(r.status), cut(r.title)] }))} />
    </>;
  } else if (id === "mix_carbon") {
    const mix = list(sec.mix);
    const hours = Array.isArray(sec.intensity_by_hour) ? (sec.intensity_by_hour as unknown[]) : [];
    const pts = hours.map((v, i) => ({ t: `${String(i).padStart(2, "0")}:00`, v })).filter((p): p is { t: string; v: number } => typeof p.v === "number" && Number.isFinite(p.v));
    const hourHeld = typeof sec.intensity_by_hour_held === "string" && sec.intensity_by_hour_held ? sec.intensity_by_hour_held : pts.length < 24 ? "not held: the file holds fewer than 24 hours" : null;
    const hourTip = ["Carbon intensity by hour of day in the place's own clock, kg CO2/MWh, the mean of each hour.", sec.intensity_by_hour_period ? `Period: ${periodWords(text(sec.intensity_by_hour_period))}.` : "", sourceWords(S, text(sec.intensity_by_hour_src) || null), "Put the mouse on the line for an hour's figure."].filter(Boolean).join(" ");
    extra = <>
      <p className="mt-1" data-sr-trend="intensity_by_hour"><Tip tip={withLink(hourTip, S, text(sec.intensity_by_hour_src) || null)}>By hour of day</Tip>:{" "}
        {hourHeld ? <Held held={hourHeld} what="Carbon intensity by hour of day" said /> : <span className="inline-block bg-white p-1 align-middle"><InlineSpark values={pts} label={`${place.name}: carbon intensity by hour of day, kg CO2/MWh`} width={168} height={32} /></span>}
        {!hourHeld ? <span className="ml-2 text-xs">lowest <Fig file={file} path={[...base, "intensity_by_hour", pts.reduce((m, p, i) => (p.v < pts[m].v ? i : m), 0)]} v={Math.min(...pts.map((p) => p.v))} unit="kgCO2/MWh" /> at {pts.reduce((m, p) => (p.v < m.v ? p : m), pts[0]).t}, highest <Fig file={file} path={[...base, "intensity_by_hour", pts.reduce((m, p, i) => (p.v > pts[m].v ? i : m), 0)]} v={Math.max(...pts.map((p) => p.v))} unit="kgCO2/MWh" /> at {pts.reduce((m, p) => (p.v > m.v ? p : m), pts[0]).t}</span> : null}
      </p>
      {!mix.length && typeof sec.mix_held === "string" && sec.mix_held ? <p className="mt-1">Each fuel&apos;s share of net generation: <Held held={sec.mix_held} what="Each fuel's share of net generation" said /></p> : null}
      <Rows mark="mix_carbon.mix" caption="Each fuel's share of net generation" head={[{ label: "Fuel" }, { label: "Share, %", right: true, tip: isCell(mix[0]?.share_pct) ? tipOf(mix[0].share_pct as Cell, "Share of net generation") : undefined }]}
        rows={mix.map((m, i) => ({ key: `${text(m.fuel)}|${i}`, cells: [fuelWords(m.fuel), cellAt(m.share_pct, [...base, "mix", i, "share_pct"], `${text(m.fuel)}, share of net generation`, false)] }))} />
    </>;
  } else if (id === "imports") {
    const partners = list(sec.partners);
    extra = <Rows mark="imports.partners" caption="The three neighbours it took most from, net" head={[{ label: "Neighbour" }, { label: "Net imports from it, MWh", right: true, tip: isCell(partners[0]?.net_import_mwh) ? tipOf(partners[0].net_import_mwh as Cell, "Net imports from the neighbour") : undefined }]}
      rows={partners.map((p, i) => ({ key: `${text(p.ba)}|${i}`, cells: [<>{words(p.name) ?? words(p.ba)}{text(p.ba) && text(p.name) ? <span className="ml-1 text-xs">({text(p.ba)})</span> : null}</>, cellAt(p.net_import_mwh, [...base, "partners", i, "net_import_mwh"], `Net imports from ${text(p.name) || text(p.ba)}`, false)] }))} />;
  } else if (id === "datacenters") {
    const rows = list(sec.list);
    const heldTable = ["datacenter_facilities", "datacenter_projects"].find((t) => siteHolds(t, null));
    // the file's own reason for an empty list first; then the site's own hold, whatever the file carries
    const listHeld = typeof sec.list_held === "string" && sec.list_held ? sec.list_held : heldTable && rows.length ? siteHoldWords(heldTable) : null;
    extra = listHeld ? <p className="mt-1">The datacenters there: <Held held={listHeld} what="The datacenters there" table={heldTable ?? "datacenter_facilities"} said /></p>
      : <Rows mark="datacenters.list" caption="The datacenters there, the largest stated first" head={[{ label: "Name: opens its source" }, { label: "Kind" }, { label: "Operator" }, { label: "State" }, { label: "County" }, { label: "MW stated", right: true }, { label: "Status" }]}
        rows={rows.map((r, i) => ({ key: `${i}`, cells: [link(r.name, r.source_url, "datacenter"), words(r.kind), words(r.operator), words(r.state), words(r.county), num(file, [...base, "list", i, "mw"], r.mw), words(r.status)] }))} />;
  }
  return (
    <div className="border-t border-rule py-2" data-sr-section={id} data-sr-section-state="shown">
      {head}
      {own.length ? (
        <dl className="mt-1 grid gap-x-6 gap-y-1 sm:grid-cols-2 xl:grid-cols-3" data-sr-counts={own.length}>
          {own.map((k) => { const c = sec[k] as Cell; return (
            <div key={k} className="flex items-baseline justify-between gap-3 border-b border-rule/60 py-0.5" data-sr-count={`${id}.${k}`}>
              <dt><Tip tip={tipOf(c, label(k))}>{label(k)}</Tip></dt>
              <dd className="whitespace-nowrap text-right tabular-nums">{cellAt(c, [...base, k], `${label(k)}, ${place.name}`)}</dd>
            </div>
          ); })}
        </dl>
      ) : null}
      {extra}
    </div>
  );
}

function PlacePanel({ q, index, id }: { q: Q; index: IndexFile; id: string }) {
  const p = index.places.find((x) => x.id === id) as Place;
  const place = loadPlace(index, id), file = placePath(index, id);
  const close = <SiteLink href={srHref(q, { sropen: null })} gate="plain" className="ml-2 inline-block py-1 font-sans text-xs underline" data-sr-close={id}>Close</SiteLink>;
  // white, not the paper of the tab's other panels: its lists are tables that scroll inside their frames, and the
  // brand draws a frame's edges and first column on white (app/tokens.css)
  return (
    <section id={PLACE_ANCHOR} className="mb-6 border border-rule bg-white px-4 py-3 text-sm" aria-label={`${p.name}: its counts`} data-sr-place={id} data-sr-place-state={place && file ? "file" : "none"}>
      <h3 className="font-serif text-lg">{p.name}{close}</h3>
      <p className="mt-1 text-xs" data-sr-place-about="1">
        <Tip tip={KIND_TIP[p.kind]}>{KIND_WORDS[p.kind]}</Tip>
        {p.code ? <>, EIA code {p.code}</> : null}
        {/* chain 795 (the All grids audit of 28 November, finding 1): a region's file names the members its sum counts and
            those it leaves out; a file built before that names none, and the index's members are listed as they were */}
        {p.members.length > 1 ? place?.members_counted?.length && place.members_left_out
          ? <span data-sr-members="counted">; the authorities its demand sums: {place.members_counted.join(", ")}{place.members_left_out.length ? <>; <Tip tip="An authority is counted when it reports at least 90 percent of the hours of the period and the 12 months before it. These are in the region and are in neither its peak, the growth of the peak nor its imports over demand; a year's figure counts an authority that reports 90 percent of that year.">left out of the sum</Tip>: {place.members_left_out.join(", ")}</> : null}</span>
          : <>; its authorities: {p.members.join(", ")}</> : null}
        {p.ref_hub ? <>; the hub its prices are read at: {p.ref_hub}</> : null}
        ; its clock: {p.tz}
      </p>
      {!place || !file ? (
        <p className="mt-2"><Held held="not held: this place's own file is not on this build of the site; the table's row is all the page holds of it" what={`${p.name}: its counts`} /></p>
      ) : (
        <div className="mt-2">
          {index.sections.map((s) => <PlaceSection key={s.id} q={q} id={s.id} title={s.title} place={place} file={file} counts={s.counts} entity={p.ref_hub} />)}
        </div>
      )}
    </section>
  );
}

// ---- the section -------------------------------------------------------------------------------------------------------

/** One line near the top of the tab that leads to the section: it stands under the hub table, a long way down. Drawn
 *  only when the regions files are the data machine's (not the contract's examples). */
export function RegionsJump() {
  if (loadRegions().state !== "files") return null;
  return <p className="mb-3 text-sm" data-sr-jump="1">Under the table: <a href={`#${ANCHOR}`} className="inline-block py-0.5 underline">{REGIONS_TITLE.toLowerCase()}, every region side by side</a>.</p>;
}

export function RegionsSection({ q }: { q: Q }) {
  const got = loadRegions();
  const frame = (state: string, body: ReactNode) => (
    // every hover's trigger and every blank is a target 24 px high (WCAG 2.2, target size), as the tab's own cells are
    <section className="mt-4 min-w-0 lg:col-span-2 [&_button[data-tip-trigger]]:min-h-6 [&_button[data-tip-trigger]]:min-w-6 [&_[data-llr-blank]_button]:h-6 [&_[data-sr-downloads]_button]:inline-block [&_[data-sr-downloads]_button]:py-0.5" id={ANCHOR} aria-label={REGIONS_TITLE} data-llr="regions" data-sr="1" data-sr-state={state}>
      <h2 className="mb-2 border-b border-rule pb-1 font-serif text-xl text-accent">{REGIONS_TITLE}</h2>
      {/* chain 1010, Part 2 (SIT-17): the title asks where; no column here is a study of a connection, and the section says so */}
      <p className="mb-3 max-w-3xl text-sm" role="note" data-sr-study="1">{REGIONS_STUDY_WORDS}</p>
      {body}
    </section>
  );
  if (got.state !== "files") {
    return frame(got.state, (
      <p className="mb-3 max-w-4xl text-sm" data-sr-not-built="1">
        Every region, market operator and large balancing authority side by side, a count a column: price, congestion, how tight the grid runs, what waits to connect, the large-load rules, carbon, what it leans on its neighbours for, what is spare, how well its demand is forecast, and the datacenters already there.{" "}
        <Tip tip={got.why} data={{ "sr-held": "not built" }}>not built yet</Tip>
      </p>
    ));
  }
  const { index } = got;
  // the site's own holds applied to the table before the sort, the CSV and the cells read it (finding 2 of the audit)
  const table = shownTable(got.table, index);
  const c = choiceOf(q, table, index);
  const rows = rowsShown(table, c), cols = colsDrawn(table, c);
  const counts = Object.fromEntries(KINDS.map((k) => [k, table.rows.filter((r) => r.kind === k).length])) as Record<Kind, number>;
  const address = srHref(q, {}, ANCHOR);
  return frame("files", (
    <>
      <p className="mb-3 max-w-4xl text-sm" data-sr-lead="1">
        {table.rows.length} places side by side, a row a place and a column a count: {KINDS.filter((k) => counts[k]).map((k, i, all) => <span key={k}>{i ? (i === all.length - 1 ? " and " : ", ") : ""}{counts[k]} <Tip tip={k === "ba" && index.ba_floor_mw ? `${KIND_TIP.ba} The floor: ${index.ba_floor_mw.toLocaleString("en-US")} MW${index.ba_floor_period ? `, over ${periodWords(index.ba_floor_period)}` : ""}.` : KIND_TIP[k]}>{KIND_PLURAL[k]}</Tip></span>)}.
        {" "}Each count is <Tip tip={`As its publisher printed it, or a plain arithmetic of it (a share, a sum, a mean, a percentile, a count of hours), from tables the warehouse already holds. A count's period and source are in its column's hover. Files built ${utcWords(table.built)}.`}>its publisher&apos;s own</Tip>; nothing is scored or ranked. Press a place&apos;s name for everything its file holds.
        {/* a reader meets blank cells in the first rows (three operators' prices): what a blank is, said once */}
        {" "}<span data-sr-blank-said="1">A blank cell is a count held for a license; a word in a cell is why a count is not shown. The reason is on its hover.</span>
      </p>
      <RegionsChoices key={`${c.cols.join(",")}|${c.kind}|${c.a}|${c.b}`} q={q} columns={table.columns} sections={index.sections.map((s) => ({ id: s.id, title: s.title }))} chosen={c.cols} defaults={defaultCols(table.columns)}
        kind={c.kind} a={c.a} b={c.b} places={table.rows.map((r) => ({ id: r.id, name: r.name, kind: r.kind }))} counts={counts} />
      {c.a || c.b ? <AbPanel q={q} c={c} table={table} index={index} /> : null}
      {c.open ? <PlacePanel q={q} index={index} id={c.open} /> : null}
      <p className="mb-2 text-sm" role="status" data-sr-shown={`${rows.length}|${table.rows.length}`} data-sr-sorted={`${c.sort}|${c.dir}`}>
        {rows.length} of {table.rows.length} places shown{c.kind !== "all" ? ` (the ${KIND_PLURAL[c.kind]})` : ""}, {sortWords(c, table)}. The order is the {c.sort === NAME_SORT ? "file" : "column"}&apos;s, not a ranking of places.{" "}
        <RegionsDownload csv={tableCsv(table, rows, cols, address)} rows={rows.length} cols={cols.length} />
      </p>
      <PlacesTable q={q} c={c} table={table} index={index} />
      <FrameToStart at={`${c.sort}|${c.dir}|${c.cols.join(",")}`} />
    </>
  ));
}
