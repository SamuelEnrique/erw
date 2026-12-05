// Energy Research Warehouse (ERW) site, session 12410 (chain 805, window 3's hostile read P3): the license /terms prints
// beside each source of the registry. The registry's own column (warehouse/metadata/sources.csv) said "public" for
// MISO's, NYISO's and ISO-NE's price and queue sources, though each publisher's verdict
// (warehouse/metadata/license_verdicts.csv) asks for written permission and the rest of the site holds those grids as
// "license needed" (lib/license.ts). A source the registry calls public is printed "license needed" when its publisher's
// verdict is anything but "may be public", or when it feeds a table held for that publisher. Pure: no read of the
// database or of a publisher; the page passes the bundled verdicts (content/docs.json, scripts/build-content.mjs).
import { LICENSE_NEEDED, gridName, gridOfEntity, licenseNeeded, licensePublishers } from "@/lib/license";

export type RegistrySource = { source: string; publisher: string; license: string; tables: string };
export type PublisherVerdict = { key: string; verdict: string };

export const PUBLIC = "public";
export const MAY_BE_PUBLIC = "may be public";

/** The names a source's publisher may carry in the verdicts and the holds: the registry's own name, and for a grid
 *  operator's source ("miso:rt_lmp_final") the grid's short name ("MISO"), as the verdicts and the holds write it. */
export function publisherKeys(s: Pick<RegistrySource, "source" | "publisher">): string[] {
  const grid = gridOfEntity(s.source);
  return grid ? [s.publisher, gridName(grid)] : [s.publisher];
}

/** The license /terms prints for one source: the registry's own when it is not "public"; else "license needed" when
 *  the publisher's verdict is not "may be public" or a table the source feeds is held for that publisher; else "public". */
export function sourceLicense(s: RegistrySource, verdicts: PublisherVerdict[], now: Date = new Date()): string {
  if (s.license !== PUBLIC) return s.license;
  const keys = publisherKeys(s);
  const byVerdict = verdicts.some((v) => keys.includes(v.key) && v.verdict !== MAY_BE_PUBLIC);
  const byHold = s.tables.split(";").map((t) => t.trim()).filter(Boolean)
    .some((t) => licenseNeeded(t, now) && licensePublishers(t).some((p) => keys.includes(p)));
  return byVerdict || byHold ? LICENSE_NEEDED : PUBLIC;
}
