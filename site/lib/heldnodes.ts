// Energy Research Warehouse (ERW) site, chain 800, session 13063 (the laptop's audit row LA28, found by the payload
// check after it: site/scripts/check-reviewer-payload.mjs). The Network view's snapshot names each balancing authority's
// grid operator (node.iso: "NYISO", "ISO-NE", "PJM", "MISO") in the component's props, which reach a reviewer's
// browser in the page's payload. Once the held grids' picker segments were left out on the server (app/grid/page.tsx),
// "NYISO" was carried there and shown nowhere. For any request but the internal view's, a held grid's node keeps its
// code, name and EIA-930 figures (whether those stay is a question for Samuel's ruling on EIA's figures for a held
// grid) and loses only the operator's label, which the panel draws as a link to that grid's page, an address a reviewer
// is refused (lib/reviewer.ts queryMay). No imports but types and lib/reviewer.ts, so a node test reads it as it is.
import { heldWord } from "@/lib/reviewer";

type Node = { iso: string | null };

/** The snapshot as a request reads it: whole for the internal view; else each held grid's node without its operator. */
export function heldNodesOut<S extends { nodes: Node[] }, R extends { snap: S }>(read: R, internal: boolean): R {
  if (internal) return read;
  return { ...read, snap: { ...read.snap, nodes: read.snap.nodes.map((n) => (n.iso && heldWord(n.iso) ? { ...n, iso: null } : n)) } };
}
