// Energy Research Warehouse (ERW) site, chain 800, session 13090 (the laptop's audit of main, 5 December 2026, rows LA13
// to LA18; Samuel's rulings of 4 December 2026: batteries are out of anything a reviewer reaches, a grid's own totals that
// include batteries stay whole, and LA15's ruling: the storage group is folded into "Other" for a reviewer). Pure, no
// imports: the components, the route handlers and the node tests read it as it is.
//
// The Grid tool groups EIA-930's fuels in eight groups, one of them "Storage" (battery, pumped storage, other and
// unknown storage). For the internal view every group is drawn as it was. For any other request (a reviewer's page is
// the server's narrow form: lib/internalview.ts) the storage group's megawatts are added to "Other", so a bar, a share
// or a table still sums to the grid's whole total, and no group, row, layer or word names storage. The mix files'
// sources (data/mix/<grid>.json: storage_share_pct, storage_mwh, avg.storage) fold the same way. Where a figure is a
// capacity or a share of capacity for storage alone (the stress and supply views' "Storage" and "Hydro and storage"
// rows, the battery fleet's columns), a reviewer is not drawn it: it is no total, and the internal view keeps it.

/** A fuel group's key or a source's key, as a reviewer reads it: storage folded into other. */
export function foldedKey(key: string, reviewer: boolean): string {
  return reviewer && key === "storage" ? "other" : key;
}

/** The groups a page lists (a legend, a column, a layer): for a reviewer, every group but storage. */
export function groupsFor<T extends { key: string }>(groups: readonly T[], reviewer: boolean): T[] {
  return reviewer ? groups.filter((g) => g.key !== "storage") : [...groups];
}

/** A key, a variable or a name a reviewer is not drawn on its own (a storage or battery source, row or column). */
export const STORAGE_WORD = /batter|storage/i;

/** An EIA-930 fuel variable's own words ("net_generation_solar_with_battery_mw" reads "solar with battery"). */
const words = (variable: string) => variable.replace(/^net_generation_/, "").replace(/_mw$/, "").split("_").join(" ");

/** Rows of one hour or one window, fuel by fuel as EIA names them, as a reviewer is drawn them: a row whose name says
 *  battery or storage is added to the row "other" (made when the grid reports none), every other row as it is. The
 *  values are summed, nothing is dropped, so the rows add to what they added to before. */
export function foldRows<R extends { variable: string; value: number }>(rows: readonly R[], reviewer: boolean, otherVariable = "net_generation_other_mw"): { variable: string; value: number; folded: boolean }[] {
  if (!reviewer) return rows.map((r) => ({ variable: r.variable, value: r.value, folded: false }));
  const keep = rows.filter((r) => !STORAGE_WORD.test(words(r.variable)));
  const moved = rows.filter((r) => STORAGE_WORD.test(words(r.variable)));
  const out = keep.map((r) => ({ variable: r.variable, value: r.value, folded: false }));
  if (!moved.length) return out;
  const add = moved.reduce((a, r) => a + r.value, 0);
  const other = out.find((r) => r.variable === otherVariable);
  if (other) { other.value += add; other.folded = true; } else out.push({ variable: otherVariable, value: add, folded: true });
  return out;
}

type PeriodLike = { avg: Record<string, (number | null)[]> } & Record<string, unknown>;

/** A mix file's period (lib/mix2.ts Period) as a reviewer is drawn it: the storage source's hourly MW, share and MWh
 *  added to "other", and the storage keys gone. The internal view's period is returned as it is. */
export function foldPeriod<P extends PeriodLike>(p: P, reviewer: boolean): P {
  if (!reviewer || !p) return p;
  const s = p.avg.storage;
  const avg: Record<string, (number | null)[]> = { ...p.avg };
  delete avg.storage;
  if (s) {
    const o = p.avg.other ?? [];
    avg.other = Array.from({ length: Math.max(o.length, s.length) }, (_, h) => (o[h] == null && s[h] == null ? null : Math.round(((o[h] ?? 0) + (s[h] ?? 0)) * 10) / 10));
  }
  const out: Record<string, unknown> = { ...p, avg };
  for (const [k, ok] of [["storage_share_pct", "other_share_pct"], ["storage_mwh", "other_mwh"]] as const) {
    if (p[k] !== undefined && p[k] !== null) {
      const sum = Number(p[ok] ?? 0) + Number(p[k]);
      out[ok] = k === "storage_share_pct" ? Math.round(sum * 100) / 100 : Math.round(sum * 10) / 10;
    }
    delete out[k];
  }
  return out as P;
}
