// Energy Research Warehouse (ERW) site, the Grid tool's Mix tab (session 7725, 17 November 2026; decided by chain 795 on 29 November 2026,
// ranked entry 24): the tab's demand is the hourly snapshot's (the hourly refresh's object, the node's demand_mw at
// demand_ts), as the Network tab reads it, where that hour is newer than the daily table's newest hour
// (eia930_all_demand); otherwise the table's (until then, always the table's). Only the hourly refresh's demand is taken
// (demand_src "hourly", the hour in demand_recent), the Network tab's own rule for its netsnap key, so the check can find
// the hour; the committed file's demand is the daily table's own. No imports beyond types: Node runs this file as it is.

export type DemandRow = { entity: string; variable: string; ts_utc: string; value: number; unit?: string; freq?: string };
export type SnapNode = { id: string; demand_mw: number | null; demand_ts: string | null; demand_src?: string; demand_recent?: Record<string, number> };

export function pickDemand(table: DemandRow | undefined, node: SnapNode | undefined, entity: string): { d: DemandRow | undefined; fromSnap: boolean } {
  const hourly = node?.demand_src === "hourly" && !!node.demand_ts && node.demand_recent?.[node.demand_ts] === node.demand_mw;
  const fromSnap = !!(node && hourly && node.demand_mw !== null && node.demand_ts && (!table || Date.parse(node.demand_ts) > Date.parse(table.ts_utc)));
  return fromSnap ? { d: { entity, variable: "demand_mw", ts_utc: node!.demand_ts!, value: node!.demand_mw!, unit: "MW", freq: "PT1H" }, fromSnap } : { d: table, fromSnap };
}
