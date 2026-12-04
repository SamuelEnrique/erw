// Energy Research Warehouse (ERW) site, chain 805 (session 12405, part C 2): the data page's index of sources by
// publisher, from the source registry (warehouse/metadata/sources.csv, DOCS.sources) and the live catalogue: each
// publisher's reports, the licenses they carry, how many tables they feed and the newest day one of those tables was
// read. News outlets are left out (their stories are scored, not republished; the terms list them). And the method notes
// grouped by tool (data/tool_methods.json, written by scripts/write-tool-methods.mjs), less the battery and generator
// tools and every note about them (Samuel's ruling of 4 December 2026: not listed in a reviewer's view).
import type { CatalogueRow } from "@/lib/data";
import { NEVER } from "@/lib/reviewer";
import toolMethods from "@/data/tool_methods.json";

export type Publisher = { publisher: string; reports: string[]; licenses: string[]; tables: number; newest: string | null };

export function publishers(sources: readonly { publisher: string; report: string; license: string; tables: string }[], cat: readonly CatalogueRow[]): Publisher[] {
  const last = new Map(cat.map((r) => [r.table_name, r.last_run]));
  const by = new Map<string, { reports: Set<string>; licenses: Set<string>; tables: Set<string> }>();
  for (const s of sources) {
    if (s.report.startsWith("news stories")) continue;
    const e = by.get(s.publisher) ?? { reports: new Set(), licenses: new Set(), tables: new Set() };
    e.reports.add(s.report);
    if (s.license) e.licenses.add(s.license);
    for (const t of (s.tables ?? "").split(";").map((x) => x.trim()).filter(Boolean)) e.tables.add(t);
    by.set(s.publisher, e);
  }
  return [...by.entries()].map(([publisher, e]) => {
    const days = [...e.tables].map((t) => last.get(t)).filter((x): x is string => !!x).sort();
    return { publisher, reports: [...e.reports].sort(), licenses: [...e.licenses].sort(), tables: [...e.tables].filter((t) => last.has(t)).length, newest: days.at(-1) ?? null };
  }).sort((a, b) => a.publisher.localeCompare(b.publisher));
}

/** A note about a battery or a generator's earnings, not listed (the tools themselves are left out by lib/reviewer.ts NEVER). */
const NOTE_WORDS = /batter|generator_earns|storage|shoulder|game/i;

/** The notes /data does not list. Chain 800, session 12210 (hostile read M1 and M2, Samuel's word of 4 December 2026):
 * besides the words above, every note a reviewer may not open (lib/reviewer.ts NEVER on /data/methods/<slug>: the held
 * grids' notes, datacenter_pays_algorithm, events), so the list and the gate cannot disagree. The page is one static
 * page for every reader, so the filter runs on the server and the HTML a reviewer receives does not name them; the
 * owner still opens each by its address. */
export const NOTE_NOT_LISTED = { test: (slug: string): boolean => NOTE_WORDS.test(slug) || NEVER.test(`/data/methods/${slug}`) };

export type ToolNotes = { href: string; label: string; methods: string[] };

/** The method notes each tool links, its own first, less the tools and notes not listed. */
export function notesByTool(): ToolNotes[] {
  return (toolMethods as { tools: ToolNotes[] }).tools
    .filter((t) => !NEVER.test(t.href) && !NEVER.test(t.label) && !["/about", "/data"].includes(t.href))
    .map((t) => ({ ...t, methods: t.methods.filter((m) => !NOTE_NOT_LISTED.test(m)) }))
    .filter((t) => t.methods.length > 0);
}
