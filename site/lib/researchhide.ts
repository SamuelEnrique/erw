// Energy Research Warehouse (ERW) site, chain 805 (session 12410, window 3's hostile read, rows R1 and L1): what Research
// (/research and /research/<week>) leaves out for any reader who is not the internal view. Samuel's ruling of 4 December
// 2026: no battery tool, page, finding or table is linked or named to a reviewer; his order for this page: "no battery
// card, table or menu item on /research for a reviewer, filtered on the server". The test is lib/reviewer.ts NEVER (the
// one list of what a reviewer never sees: batter, storage and the rest), put to every name and title a part of the page
// carries: a finding card's ids, title and tables; a catalogue entry's; a template's; a week's chart of the rule; a
// Digest chart's title, fact and table; a table's name. What it leaves out is not drawn at all, so no title of it
// reaches the page's HTML or its data for the browser. The week's chart also loses its model-and-cost note (note_by),
// which only the internal view reads.
//
// Pure: no fs, no cookies, no fetch, so the node test (scripts/test-research-no-battery.mjs) runs it on sample rows.
// Which reader is the internal view is read by the pages themselves (lib/researchviewer.ts).
import { NEVER } from "@/lib/reviewer";
import { HELD_GRID_WORD } from "@/lib/reviewer";   // chain 800, session 13060 (row LA2); the line above is pinned (tests 12405)
import type { Analysis, ChartOfWeek, DigestChart } from "@/lib/markdown";

/** Does any of these names or words match NEVER? */
export function heldWords(...parts: unknown[]): boolean {
  return parts.some((p) => NEVER.test(Array.isArray(p) ? p.join(" ") : String(p ?? "")));
}

/** A finding card (or a catalogue entry): its ids, title and the tables it read. */
export function cardShown(c: { id: string; card_id?: string; title: string; tables?: string[] }): boolean {
  return !heldWords(c.id, c.card_id, c.title, c.tables ?? []);
}

/** A table's name (the Ask form's list of tables). */
export function tableShown(name: string): boolean {
  return !heldWords(name);
}

/** A weekly template, a gallery entry or a result row of the rule. Chain 800, session 13060 (the laptop's audit row LA2;
 *  Samuel's ruling: held grids show "license needed", no figure of their own operator): nor one whose name or title is a
 *  held grid's own (the gallery's watch_nyiso_reg, "NYISO regulation, day-ahead", NYISO's own prices; its file answers 404
 *  to a reviewer, proxy.ts HELD_FILES). A template that reads several grids' tables, a held one's among them, and draws
 *  only the open grids (peak_premium_block) is not named for one and stays. */
// chain 800, session 13000: the templates warehouse/analysis/watch.py holds (HELD_WATCH) whose names carry no held word
const HELD_TEMPLATES = new Set(["watch_spp_regup"]);

export function templateShown(t: { template: string; title?: string; tables?: string[] }): boolean {
  if (HELD_TEMPLATES.has(t.template)) return false;
  return !heldWords(t.template, t.title, t.tables ?? []) && !HELD_GRID_WORD.test(`${t.template} ${t.title ?? ""}`);
}

/** A week's chart of the rule: its template, title, subtitle, tables and the finding it was picked for. */
export function weekShown(c: ChartOfWeek | undefined): boolean {
  return Boolean(c) && !heldWords(c!.template, c!.title, c!.subtitle, c!.tables ?? [], c!.finding ?? "");
}

/** A week's chart as a reader who is not the internal view reads it: no model-and-cost note, and none of the measures
 *  that also moved whose template or words NEVER matches. */
export function weekForReader(c: ChartOfWeek): ChartOfWeek {
  return { ...c, note_by: "", also_moved: (c.also_moved ?? []).filter((m) => !heldWords(m.template, m.title, m.finding)) };
}

/** A chart of the Digest: its title, fact and table. */
export function digestShown(c: DigestChart | undefined): boolean {
  return Boolean(c) && !heldWords(c!.title, c!.fact, c!.table);
}

/** The Automated Analysis bundle as a reader who is not the internal view reads it: the weeks whose chart is shown (each
 *  without its note), each week's results and skipped templates without a held one, and the templates and the gallery
 *  without one. A week whose chosen template is held keeps its results, with no row marked as picked. */
export function analysisForReader(a: Analysis): Analysis {
  const weeks = Object.fromEntries(Object.entries(a.weeks ?? {}).filter(([, c]) => weekShown(c)).map(([w, c]) => [w, weekForReader(c)]));
  const results = Object.fromEntries(Object.entries(a.results ?? {}).map(([w, r]) => [w, {
    ...r,
    picked: heldWords(r.picked) ? "" : r.picked,
    results: r.results.filter((x) => templateShown(x) && !heldWords(x.headline?.label)),
    skipped: r.skipped.filter((s) => !heldWords(s.template, s.reason)),
  }]));
  return {
    ...a, weeks, results,
    templates: (a.templates ?? []).filter((t) => templateShown(t)),
    gallery: { ...a.gallery, templates: (a.gallery?.templates ?? []).filter((t) => templateShown(t)) },
  };
}
