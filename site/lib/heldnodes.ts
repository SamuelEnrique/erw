// Energy Research Warehouse (ERW) site, chain 800, session 13063 (the laptop's audit row LA28, found by the payload
// check after it: site/scripts/check-reviewer-payload.mjs). The Network view's snapshot names each balancing authority's
// grid operator (node.iso: "NYISO", "ISO-NE", "PJM", "MISO") in the component's props, which reach a reviewer's
// browser in the page's payload. Once the held grids' picker segments were left out on the server (app/grid/page.tsx),
// "NYISO" was carried there and shown nowhere. For any request but the internal view's, a held grid's node keeps its
// code, name and EIA-930 figures (whether those stay is a question for Samuel's ruling on EIA's figures for a held
// grid) and loses only the operator's label, which the panel draws as a link to that grid's page, an address a reviewer
// is refused (lib/reviewer.ts queryMay). No imports but types and lib/reviewer.ts, so a node test reads it as it is.
import { HELD_GRID_WORD, heldWord } from "@/lib/reviewer";

type Node = { iso: string | null };

/** The snapshot as a request reads it: whole for the internal view; else each held grid's node without its operator. */
export function heldNodesOut<S extends { nodes: Node[] }, R extends { snap: S }>(read: R, internal: boolean): R {
  if (internal) return read;
  return { ...read, snap: { ...read.snap, nodes: read.snap.nodes.map((n) => (n.iso && heldWord(n.iso) ? { ...n, iso: null } : n)) } };
}

// Chain 800, session 13124 (the laptop's audit row LA86). The price map's file (data/regions/prices_map.json, served at
// /grid/prices-map and fetched by components/grid/MapPrice.tsx when the reader turns the map's color to price) names,
// beside the prices of CAISO, ERCOT and SPP, five tables of the held grids' own prices in `tables`
// (isone_dam_zone_prices, nyiso_rtm_zone_prices and their kin) and each held grid's price points in `grids[].nodes`
// (ISO-NE's 9, NYISO's 11). No figure of theirs, but their own names, which the map never draws. The reviewer's form,
// at /grid/prices-map, leaves those out; the internal view's, at /internal/full/grid/prices-map (lib/fullpaths.ts), is
// the file whole. Each held grid's entry in `bas` and `grids` stays, with its state and its words ("license needed",
// "paused"): the map draws those (row LA55, Samuel's question 11 on the held grids' names and EIA's figures).

type PriceGrid = { grid?: unknown; iso?: unknown; state?: unknown; nodes?: unknown } & Record<string, unknown>;

const heldGrid = (g: PriceGrid): boolean =>
  g.state !== "shown" || (typeof g.grid === "string" && heldWord(g.grid)) || (typeof g.iso === "string" && heldWord(g.iso));

/** The price map as a reviewer receives it: no held grid's price points, no table named for a held grid. */
export function heldPricesOut(map: unknown): unknown {
  if (!map || typeof map !== "object" || Array.isArray(map)) return map;
  const m = map as Record<string, unknown>;
  const out: Record<string, unknown> = { ...m };
  if (Array.isArray(m.tables)) out.tables = m.tables.filter((t) => !(typeof t === "string" && HELD_GRID_WORD.test(t)));
  if (Array.isArray(m.grids)) {
    out.grids = m.grids.map((g) => {
      if (!g || typeof g !== "object" || Array.isArray(g) || !("nodes" in g) || !heldGrid(g as PriceGrid)) return g;
      const rest: Record<string, unknown> = { ...(g as PriceGrid) };
      delete rest.nodes;
      return rest;
    });
  }
  return out;
}

/** A price map file's bytes read through heldPricesOut, as the text the route answers with. */
export function heldPricesText(body: Uint8Array): string {
  return JSON.stringify(heldPricesOut(JSON.parse(new TextDecoder().decode(body))));
}
