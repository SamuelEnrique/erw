// Energy Research Warehouse (ERW) site, session 87: who owns the batteries (/storage/owners, in review). The page's
// model. Every number is a row of storage_owners_monthly (warehouse/derived/storage_owners.py; EIA-860M, derived),
// carried to the page by data/storage_owners.json: the table is held out of the live set while the live site is
// frozen, so the page reads the committed snapshot and not Supabase. This file picks and sorts the snapshot's values
// and does no arithmetic on them. No imports: Node runs this file as it is.

export const TABLE = "storage_owners_monthly";

export type Metrics = Partial<Record<
  "operating_mw" | "operating_mwh" | "operating_hours" | "operating_units" | "operating_rank" | "operating_share_pct" | "planned_mw" | "planned_units" |
  "owners_operating" | "owners_planned" | "top5_share_pct" | "top10_share_pct", number>>;
export type Snapshot = {
  table: string; month: string; built: string; source: string; source_urls: string[];
  counts: { operating_units: number; planned_units: number; owners_operating: number; owners_planned: number; owners_both: number; no_energy_units: number; vintage: string };
  grids: Record<string, Metrics & { entity: string }>;
  owners: Record<string, { name: string; grids: Record<string, Metrics> }>;
};

/** The grids a reader can pick, in the order of the storage build-out page. */
export const GRIDS = [
  { slug: "us", name: "The United States", label: "United States" },
  { slug: "caiso", name: "CAISO", label: "CAISO" },
  { slug: "ercot", name: "ERCOT", label: "ERCOT" },
  { slug: "pjm", name: "PJM", label: "PJM" },
  { slug: "miso", name: "MISO", label: "MISO" },
  { slug: "spp", name: "SPP", label: "SPP" },
  { slug: "nyiso", name: "NYISO", label: "NYISO" },
  { slug: "isone", name: "ISO-NE", label: "ISO-NE" },
  { slug: "outside_isos", name: "The rest of the country, outside the seven grids", label: "Outside the seven" },
] as const;
export type Grid = (typeof GRIDS)[number];

export const SHOWN = 25;  // the owners listed in each table

export function choices(q: Record<string, string | undefined>): { grid: Grid } {
  return { grid: GRIDS.find((g) => g.slug === q.grid) ?? GRIDS[0] };
}

export type OwnerRow = { entity: string; name: string } & Metrics;

/** The table's check key of one value: the row it is. */
export const rowKey = (entity: string, grid: string, metric: string, month: string) => `series|${TABLE}|${entity}|${grid}_${metric}|${month}-01T00:00:00Z`;

export function view(s: Snapshot, grid: Grid) {
  const g = s.grids[grid.slug];
  const rows: OwnerRow[] = [];
  for (const [entity, o] of Object.entries(s.owners)) {
    const m = o.grids[grid.slug];
    if (m) rows.push({ entity, name: o.name, ...m });
  }
  // operating: by the table's own rank (largest first; the builder breaks ties by name, so a rank is given once)
  const operating = rows.filter((r) => r.operating_rank !== undefined).sort((a, b) => a.operating_rank! - b.operating_rank!);
  // planned: by planned MW, then name
  const planned = rows.filter((r) => r.planned_mw !== undefined).sort((a, b) => b.planned_mw! - a.planned_mw! || a.name.localeCompare(b.name));
  return { grid: g, operating, planned, month: s.month };
}

/** Chain 1010 (AST-05): what the list is, in the owner's words, drawn above the figures on every grid. */
export const NAMES_WORDS = "These are the names that file with EIA, often one project company a plant.";
/** A company's own count of its batteries, from its annual report (data/storage_owner_reports.json): a publisher's
 *  figure, typed there from the document with the document's address, null until the document has been read. */
export type OwnerReport = { name: string; match: string; mw: number | null; as_of: string; source: string; url: string | null };
/** The sentence that sets a company's own report beside the list, in three parts (the middle one is the link to the
 *  report), or null: when the file holds no figure or no address yet, when a name of the snapshot contains the
 *  company's (it is then on a list), or when its figure is not above the largest name of the United States (it is then
 *  not "the largest owner"). The figure is the file's; nothing here is typed. */
export function reportWords(s: Snapshot, r: OwnerReport | null | undefined): { before: string; link: string; after: string; url: string } | null {
  if (!r || !r.mw || !r.url || !r.match) return null;
  const owners = Object.values(s.owners);
  if (owners.some((o) => o.name.toLowerCase().includes(r.match.toLowerCase()))) return null;
  const largest = Math.max(0, ...owners.map((o) => o.grids.us?.operating_mw ?? 0));
  if (!(r.mw > largest)) return null;
  return { before: `${r.name}, the largest owner by `, link: "its own annual report", after: ` (${shown(r.mw)} MW at ${r.as_of}), is not on this list, because most of its batteries are filed under other names.`, url: r.url };
}

/** A number as the page prints it. */
export function shown(v: number | undefined, digits = 0): string {
  return v === undefined ? "not held" : v.toLocaleString("en-US", { minimumFractionDigits: digits, maximumFractionDigits: digits });
}
export function monthName(m: string): string {
  return new Date(`${m}-15T12:00:00Z`).toLocaleString("en-US", { month: "long", year: "numeric", timeZone: "UTC" });
}
