// Energy Research Warehouse (ERW) site, chain 805 (session 12410): window 3's hostile read A5. An answer's source cell
// showed a table's whole source_report, raw codes for every grid ("caiso:PRC_INTVL_LMP;...;miso:rt_lmp_final"), so an
// ERCOT answer named MISO. It now names the publishers of the rows the answer read: the source ids whose prefix is the
// prefix of an entity read (an entity "iso:<grid>" reads as its grid), each by its short name. When no read names an
// entity, or none matches, every source id's publisher is named, as the table holds them. The codes stay in the cell's
// title, so a reader can trace them to warehouse/metadata/sources.csv.

/** Short names of the publishers, by the prefix of their source ids (warehouse/metadata/sources.csv). */
export const PUBLISHER: Record<string, string> = {
  ercot: "ERCOT", caiso: "CAISO", spp: "SPP", miso: "MISO", pjm: "PJM", nyiso: "NYISO", isone: "ISO-NE",
  eia: "EIA", eia930: "EIA", ferc: "FERC", lbnl: "Berkeley Lab", epa: "EPA", nrc: "NRC", erw: "ERW",
};

const prefixOf = (id: string) => id.trim().split(":")[0].toLowerCase();

/** The prefix an entity's rows come from: "ercot:HB_HOUSTON" is ercot's, "iso:spp" spp's, "eia930:ERCO" eia930's. */
export function entityPrefix(entity: string | undefined | null): string | null {
  if (!entity) return null;
  const [a, b] = entity.split(":");
  if (!b) return null;
  return (a.toLowerCase() === "iso" ? b : a).toLowerCase();
}

/** The publishers of the rows read, by short name, in the source_report's order, each once. */
export function publishersRead(sourceReport: string | null | undefined, entities: (string | undefined | null)[]): string[] {
  const ids = (sourceReport ?? "").split(";").map((s) => s.trim()).filter(Boolean);
  const read = new Set(entities.map(entityPrefix).filter((x): x is string => x !== null));
  const matched = ids.filter((id) => read.has(prefixOf(id)));
  const names = (matched.length ? matched : ids).map((id) => PUBLISHER[prefixOf(id)] ?? prefixOf(id).toUpperCase());
  return [...new Set(names)];
}
