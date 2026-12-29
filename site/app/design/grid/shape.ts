// Chain 1001 (session 43500): the grid page's shapes, shared by the server's facts and the browser's charts. No data and no server module in it.
export type Src = "nuclear" | "wind" | "hydro" | "coal" | "natural_gas" | "solar" | "storage" | "other";
/** The sources in the order they are stacked, with the front page's own names and colors. */
export const SOURCES: { id: Src; name: string; fill: string }[] = [
  { id: "nuclear", name: "Nuclear", fill: "#620059" }, { id: "wind", name: "Wind", fill: "#6FB1C9" }, { id: "hydro", name: "Water", fill: "#3F7C93" }, { id: "coal", name: "Coal", fill: "#4A463E" },
  { id: "natural_gas", name: "Natural gas", fill: "#9C9484" }, { id: "solar", name: "Sun", fill: "#F4C542" }, { id: "storage", name: "Storage", fill: "#175E54" }, { id: "other", name: "Everything else", fill: "#D3CCBC" },
];
export type Packed = Partial<Record<Src | "use", string>>;
/** A plant the reports give more than it can make, the years they did so, and the hours of this week. */
export type Over = { plant: string; mw: number; vintage: string; years: string[]; hours: number; most: number; gwh: Record<string, number> };
/** Where a region's reports count its batteries' charging as use: the hours they stood idle and those they charged hard, what the reports miss by in each, and the week's average charging. GW. */
export type Twice = { idle: number; idleGap: number; busy: number; busyGap: number; busyCharge: number; charge: number };
export type Near = { id: string; name: string; gw: number; year: Record<string, number> };
/** What storage gave and what it took in each hour, MW, both counted up from zero: for California, whose batteries are filed with other plants, and for the country, where each region's are added up so that one region's charging is not set off against another's giving. */
export type Cells = { name: string; gave: number[]; took: number[] };
export type Region = {
  cells?: Cells | null; plain?: number; twice: Twice | null; heavy: number | null;   // the week's use against the same week a year before, percent
  id: string; name: string; tz: string; week: Packed; blank: string[]; use: number; made: number; net: number; missing: number; head: string; deck: string;
  years: Record<string, { months: number; gwh: Partial<Record<Src, number>> }>; day: { month: string; then: Record<string, number[]>; now: Record<string, number[]> };
  peaks: [string, number, string][]; top: [number, string]; record: boolean; then: number; now: number; sameMonths: number; base: string; growth: number | null; useBy: [string, number][]; over: Over | null; who: string; bas: [string, string][]; near: Near[];
};
export const sum = (a: number[]) => a.reduce((x, y) => x + y, 0);
/** Sixteen bits an hour, in units of 10 MW; the lowest number is an hour the file does not hold. */
export function unpack(b64: string): (number | null)[] {
  const raw = atob(b64), out: (number | null)[] = [];
  for (let i = 0; i < raw.length; i += 2) { let v = raw.charCodeAt(i) | (raw.charCodeAt(i + 1) << 8); if (v > 32767) v -= 65536; out.push(v === -32768 ? null : v * 10); }
  return out;
}
export type Series = { use: (number | null)[]; by: { id: Src; name: string; fill: string; mw: (number | null)[]; gave?: number[]; took?: number[] }[] };
/** California's main grid files its batteries under other, so that band falls below zero while they fill: there, storage and other are one band, in storage's color. */
export function fold(by: Series["by"]): Series["by"] {
  const st = by.find((b) => b.id === "storage"), ot = by.find((b) => b.id === "other");
  if (!st || !ot || !ot.mw.some((v) => v !== null && v < -1000)) return by;
  return by.filter((b) => b !== ot).map((b) => (b === st ? { ...b, name: "Batteries and other", mw: b.mw.map((v, i) => (v === null && ot.mw[i] === null ? null : (v ?? 0) + (ot.mw[i] ?? 0))) } : b));
}
export const series = (w: Packed, use?: number[], cells?: Cells | null): Series => {
  const by: Series["by"] = SOURCES.flatMap((s) => (w[s.id] ? [{ ...s, mw: unpack(w[s.id]!) }] : []));
  if (!cells) return { use: use ?? unpack(w.use!), by: fold(by) };
  // storage is what it gave less what it took; everything else is what is left of the two bands, so that the sum of an hour is as reported
  const st = by.find((b) => b.id === "storage"), ot = by.find((b) => b.id === "other"), net = cells.gave.map((v, i) => v - cells.took[i]);
  return { use: use ?? unpack(w.use!), by: [...by.filter((b) => b !== st && b !== ot), { ...SOURCES[6], name: cells.name, mw: net, gave: cells.gave, took: cells.took }, { ...SOURCES[7], mw: net.map((v, i) => (st?.mw[i] ?? 0) + (ot?.mw[i] ?? 0) - v) }] };
};

/** The stacked picture of a series: each source's band up from zero, what fills or draws down from zero, and the scale both stand on. */
export function stack(s: Series, W: number, H: number, head = 1.06) {
  const n = s.use.length, ok = s.use.map((_, h) => s.by.some((b) => b.mw[h] !== null));
  const over = (b: Series["by"][number], h: number) => b.gave?.[h] ?? Math.max(0, b.mw[h] ?? 0), beneath = (b: Series["by"][number], h: number) => (b.took ? -b.took[h] : Math.min(0, b.mw[h] ?? 0));   // where giving and taking are counted apart, both are drawn
  const up = s.use.map((_, h) => sum(s.by.map((b) => over(b, h)))), down = s.use.map((_, h) => sum(s.by.map((b) => beneath(b, h))));
  const top = Math.max(...up, ...s.use.map((v) => v ?? 0)) * head, least = Math.min(...down), low = least < -0.012 * top ? least * 1.1 : 0;
  const X = (h: number) => (h / (n - 1)) * W, Y = (v: number) => (H * (top - v)) / (top - low);
  const runs: [number, number][] = []; for (let h = 0; h < n; h += 1) if (ok[h]) { if (h && ok[h - 1]) runs[runs.length - 1][1] = h; else runs.push([h, h]); }
  const area = (line: number[]) => runs.map(([a, b]) => `M${X(a).toFixed(1)},${Y(0).toFixed(1)}L${line.slice(a, b + 1).map((v, i) => `${X(a + i).toFixed(1)},${Y(v).toFixed(1)}`).join("L")}L${X(b).toFixed(1)},${Y(0).toFixed(1)}Z`).join("");
  // painted from the top band down, so each needs only its own upper edge
  const base = new Array<number>(n).fill(0), bands = s.by.map((b) => { b.mw.forEach((_, h) => { base[h] += over(b, h); }); return { id: b.id, name: b.name, fill: b.fill, d: area([...base]) }; }).reverse();
  const under = new Array<number>(n).fill(0), below = low < 0 ? s.by.filter((b) => b.mw.some((_, h) => beneath(b, h) < 0)).map((b) => { b.mw.forEach((_, h) => { under[h] += beneath(b, h); }); return { id: b.id, name: b.name, fill: b.fill, d: area([...under]) }; }).reverse() : [];
  let use = "", pen = false; s.use.forEach((v, h) => { if (v === null) { pen = false; return; } use += `${pen ? "L" : "M"}${X(h).toFixed(1)},${Y(v).toFixed(1)}`; pen = true; });
  const gaps: [number, number][] = []; ok.forEach((v, h) => { if (v) return; if (gaps.length && gaps[gaps.length - 1][1] === h - 1) gaps[gaps.length - 1][1] = h; else gaps.push([h, h]); });
  return { bands, below, use, X, Y, top, low, gaps, up };
}
