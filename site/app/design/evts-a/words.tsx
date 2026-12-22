// Chain 985 (session 33059): the nine events in short words, the region each is about, and one sentence on each. The figures come from storms.json.
import type { ReactNode } from "react";
import type { Storm, Storms } from "../_lib/rest";
/** name, heat or cold, the event's page, the region it is about (none: the region furthest from usual) */
export const EVENT: Record<string, [string, "heat" | "cold" | "other", string, string?]> = {
  covid_2020: ["COVID-19", "other", "/events/covid-2020"], caiso_heat_2020: ["California heat of 2020", "heat", "/events/caiso-heat-2020", "CAL"], uri_2021: ["Winter Storm Uri", "cold", "/events/uri-2021", "TEX"],
  caiso_heat_2022: ["California heat of 2022", "heat", "/events/caiso-heat-2022", "CAL"], elliott_2022: ["Winter Storm Elliott", "cold", "/events/elliott-2022"], ercot_heat_2023: ["Texas heat of 2023", "heat", "/events/ercot-heat-2023", "TEX"],
  cold_2025: ["The cold of January 2025", "cold", "/events/cold-2025"], east_heat_2025: ["The eastern heat of 2025", "heat", "/events/east-heat-2025"], cold_2026: ["The cold of January 2026", "cold", "/events/cold-2026"] };
export const homeOf = (e: Storm) => EVENT[e.id][3] ?? Object.keys(e.regions).reduce((a, b) => (e.id === "covid_2020" ? (e.regions[b].all < e.regions[a].all ? b : a) : e.regions[b].day[1] > e.regions[a].day[1] ? b : a));
const cap = (s: string) => s[0].toUpperCase() + s.slice(1);
export function sayOf(e: Storm, s: Storms): ReactNode {
  const h = homeOf(e), n = cap(s.names[h]), r = e.regions[h];
  if (e.id === "covid_2020") return <>{EVENT[e.id][0]}: {s.names[h]} used <span className="text-accent">{Math.abs(r.all).toFixed(0)} percent less</span> than usual, for three months.</>;
  return <>{EVENT[e.id][0]}: {n} used <span className="text-accent">{r.day[1].toFixed(0)} percent more</span> than usual, for a whole day.</>;
}
