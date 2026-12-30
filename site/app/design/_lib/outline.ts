// Chain 985 (session 33013): the state lines as one path on the 975 by 610 plane the plants are placed on. Read by the server page only.
import { geoPath } from "d3-geo";
import { mesh } from "topojson-client";
import type { GeometryCollection, Topology } from "topojson-specification";
import topo from "us-atlas/states-albers-10m.json";
const t = topo as unknown as Topology;
export const outline = geoPath().digits(1)(mesh(t, t.objects.states as GeometryCollection)) ?? "";
