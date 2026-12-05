// Energy Research Warehouse (ERW) site, chain 805 (session 12405, part C 2): the data page's index of sources by
// publisher, from the source registry (warehouse/metadata/sources.csv, DOCS.sources) and the live catalogue: each
// publisher's reports, the licenses they carry, how many tables they feed and the newest day one of those tables was
// read. News outlets are left out (their stories are scored, not republished; the terms list them). And the method notes
// grouped by tool (data/tool_methods.json, written by scripts/write-tool-methods.mjs), less the battery and generator
// tools and every note about them (Samuel's ruling of 4 December 2026: not listed in a reviewer's view).
import type { CatalogueRow } from "@/lib/data";
import { NEVER, reviewerMay } from "@/lib/reviewer";
import { isLive } from "@/lib/release";
import { LICENSE_NEEDED, licenseNeeded } from "@/lib/license";
import { verdictOf } from "@/lib/packages";
import { registryListed, tableListed } from "@/lib/toolheld";  // session 13516 (laptop audit LB35): the one rule with /terms; 13520 (LB51): its form for a table
import toolMethods from "@/data/tool_methods.json";

export type Publisher = { publisher: string; reports: string[]; licenses: string[]; tables: number; newest: string | null };
export type PublisherVerdict = { key: string; verdict: string };

/** The one verdict that lets a publisher's data be public (warehouse/metadata/license_verdicts.csv). */
export const MAY_BE_PUBLIC = "may be public";

/** Session 12410 (window 3's hostile read M5): the publisher's verdict row, by its key as the registry writes the name
 * ("NYISO") or as the name's closing bracket gives it ("New York Independent System Operator (NYISO)"). */
export function verdictKey(publisher: string, verdicts: readonly PublisherVerdict[]): PublisherVerdict | null {
  return verdicts.find((v) => v.key === publisher) ?? verdicts.find((v) => v.key && publisher.includes(`(${v.key})`)) ?? null;
}

/** Session 12410 (M5): the license a source shows, from the license record, never "public" for a held publisher. A
 * publisher whose verdict is not "may be public" (needs written permission, a paid license) shows "license needed"; a
 * publisher with no verdict whose every table the record has reached is held shows "license needed", or the tables'
 * verdict ("unsettled"); any other shows the registry's license as before. */
export function sourceLicense(s: { publisher: string; license: string; tables: string }, verdicts: readonly PublisherVerdict[], now: Date = new Date()): string {
  if (s.license !== "public") return s.license;
  const v = verdictKey(s.publisher, verdicts);
  if (v) return v.verdict === MAY_BE_PUBLIC ? s.license : LICENSE_NEEDED;
  const ts = (s.tables ?? "").split(";").map((x) => x.trim()).filter(Boolean);
  const known = ts.filter((t) => verdictOf(t) !== "" || licenseNeeded(t, now));
  const held = known.filter((t) => licenseNeeded(t, now));
  const unsettled = known.filter((t) => !licenseNeeded(t, now) && verdictOf(t) !== "public");
  if (known.length === 0 || held.length + unsettled.length < known.length) return s.license;
  return held.length ? LICENSE_NEEDED : verdictOf(unsettled[0]);
}

export function publishers(sources: readonly { source?: string; publisher: string; report: string; license: string; tables: string }[], cat: readonly CatalogueRow[], verdicts: readonly PublisherVerdict[] = []): Publisher[] {
  // session 13520 (laptop audit LB51): a publisher's tables count follows the Tables list's rule (lib/toolheld.ts tableListed)
  const last = new Map(cat.filter((r) => tableListed(r)).map((r) => [r.table_name, r.last_run]));
  const by = new Map<string, { reports: Set<string>; licenses: Set<string>; tables: Set<string> }>();
  for (const s of sources) {
    // session 12410 (window 1's reviewer walk): the battery tool's own source (erw:battery_stack) and its report line are
    // not listed, for every reader (lib/about.ts TOOL_HELD_TABLE, the one rule); session 13508 (first-visit /data FD32):
    // nor the ERW's own model usage (anthropic:); session 13516 (laptop audit LB34, LB35): nor a battery, storage,
    // shoulder or seller row, by the one rule /terms reads too (lib/toolheld.ts registryListed)
    if (!registryListed(s)) continue;
    const e = by.get(s.publisher) ?? { reports: new Set(), licenses: new Set(), tables: new Set() };
    e.reports.add(s.report);
    if (s.license) e.licenses.add(sourceLicense(s, verdicts));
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

/** Is this method note listed on /data? Session 12410 (window 3's hostile read M1 and M2): the held grids' notes and the
 * notes printing their prices are left out by NEVER (lib/reviewer.ts, window 1's list), through reviewerMay in notesByTool. */
export function noteListed(slug: string): boolean {
  return !NOTE_NOT_LISTED.test(slug);
}

export type ToolNotes = { href: string; label: string; methods: string[] };

/** Session 12410 (window 3's hostile read M12): an open tool, one a reviewer may open (lib/reviewer.ts reviewerMay, which
 * applies NEVER) or one open to every visitor (lib/release.ts). */
export function toolOpen(href: string): boolean {
  return reviewerMay(href) || isLive(href);
}

/** The method notes each tool links, its own first, less the tools and notes not listed: only open tools, and only the
 * notes a reviewer may open (session 12410, M12). */
export function notesByTool(): ToolNotes[] {
  return (toolMethods as { tools: ToolNotes[] }).tools
    .filter((t) => !NEVER.test(t.href) && !NEVER.test(t.label) && !["/about", "/data"].includes(t.href))
    .filter((t) => toolOpen(t.href))
    .map((t) => ({ ...t, methods: t.methods.filter(noteListed) }))
    .map((t) => ({ ...t, methods: t.methods.filter((m) => reviewerMay(`/data/methods/${m}`)) }))
    .filter((t) => t.methods.length > 0);
}
