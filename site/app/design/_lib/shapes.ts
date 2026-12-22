// Chain 985 (session 33015): each state's own shape on the same 975 by 610 plane. Read by the server page only.
import { geoPath } from "d3-geo";
import { feature } from "topojson-client";
import type { GeometryCollection, Topology } from "topojson-specification";
import { STATES } from "@/lib/regions";
import topo from "us-atlas/states-albers-10m.json";
const t = topo as unknown as Topology;
/** each state's own shape, by its two letters */
const codeOf = Object.fromEntries(Object.entries(STATES).map(([code, name]) => [name, code]));
export const shapes: [string, string][] = feature(t, t.objects.states as GeometryCollection<{ name: string }>).features.flatMap((f) => { const code = codeOf[f.properties.name], d = geoPath().digits(1)(f); return code && d ? [[code, d] as [string, string]] : []; });
