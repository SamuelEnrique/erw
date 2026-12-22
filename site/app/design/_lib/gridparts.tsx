// Chain 985 (session 33004): what the four Grid directions share: the row that picks a grid, the sources and their inks, and
// the words for an hour. Every hour on a page is said on one clock, named once.
import { SiteLink as Link } from "@/components/SiteLink";

export const n0 = (v: number) => Math.round(v).toLocaleString("en-US").replace("-", "\u2212");
const DAY = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
/** the wall clock of standard time `off` hours behind UTC */
const at = (iso: string, off: number) => new Date(Date.parse(iso) - off * 3600e3);
export const dayOf = (iso: string, off: number, short = false) => { const d = at(iso, off), n = DAY[d.getUTCDay()]; return short ? `${n.slice(0, 3)} ${d.getUTCDate()}` : `${n} ${d.getUTCDate()} ${MON[d.getUTCMonth()]}`; };
export const clock = (h: number) => (h === 0 ? "midnight" : h === 12 ? "noon" : `${((h + 11) % 12) + 1} ${h < 12 ? "a.m." : "p.m."}`);
/** ends a sentence once: "at 2 p.m." already carries its period */
export const stop = (s: string) => (s.endsWith(".") ? s : `${s}.`);
export const hourOf = (iso: string, off: number) => clock(at(iso, off).getUTCHours());

export type By = Record<string, (number | null)[]>;
export type Source = { id: string; name: string; ink: string; of: string[] };
/** what makes power, from the bottom of the stack up; storage is not among them, because it makes none */
export const SOURCES: Source[] = [
  { id: "nuclear", name: "Nuclear", ink: "#2E2D29", of: ["nuclear"] },
  { id: "coal", name: "Coal", ink: "#6B665C", of: ["coal"] },
  { id: "gas", name: "Natural gas", ink: "#A39C8D", of: ["natural_gas"] },
  { id: "hydro", name: "Hydro", ink: "#C9C3B6", of: ["hydro"] },
  { id: "other", name: "Everything else", ink: "#E3DDD0", of: ["oil", "geothermal", "other", "unknown"] },
  { id: "wind", name: "Wind", ink: "#C67A72", of: ["wind", "wind_with_battery"] },
  { id: "solar", name: "Solar", ink: "#8C1515", of: ["solar", "solar_with_battery"] },
];
export const STORAGE = ["battery", "pumped_storage", "other_storage", "unknown_storage"];
export const add = (by: By, ids: string[], n: number) => Array.from({ length: n }, (_, i) => ids.reduce((a, id) => a + (by[id]?.[i] ?? 0), 0));

export function GridRow({ on }: { on: "ERCOT" | "US" }) {
  const G: [string, string, string][] = [["US", "The Lower 48", "/grid"], ["ERCOT", "ERCOT, Texas", "/grid?grid=ercot"], ["CAISO", "CAISO, California", "/grid?grid=caiso"], ["SPP", "SPP, the Plains", "/grid?grid=spp"]];
  return (
    <nav aria-label="Grid" className="flex flex-wrap gap-x-8 gap-y-0 border-b border-rule">
      {G.map(([id, name, href]) => <Link key={id} href={href} aria-current={id === on ? "page" : undefined} className={`-mb-px inline-flex min-h-[44px] items-center border-b-2 text-sm no-underline ${id === on ? "border-accent font-semibold text-ink" : "border-transparent text-muted hover:text-accent"}`}>{name}</Link>)}
    </nav>
  );
}
