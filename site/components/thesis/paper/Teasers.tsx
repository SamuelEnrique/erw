"use client";
// Energy Research Warehouse (ERW) site, chain 1002 (session 44011): the small drawings on the Thesis Builder landing page, one for each
// page of the sample, drawn from the same figures as the page itself (lib/thesis/paper.ts, data/thesis/*.pages.json). Each is
// the page's own argument, so no two are the same kind of drawing.
import { useWidth } from "@/components/svgchart";

const INK = "var(--ink)", RED = "var(--cardinal)", HAIR = "var(--hair)", QUIET = "var(--quiet)", HALO = { paintOrder: "stroke", stroke: "#fff", strokeWidth: 5 } as const;

/** What the country can make, year by year, if everything being built is built: today's part under each year's. */
export function Steps({ today, years, words }: { today: number; years: { year: number; v: number }[]; words: { today: string; built: string } }) {
  const [box, W] = useWidth<HTMLDivElement>(700);
  const cols = years.reduce<{ name: string; to: number }[]>((a, q) => [...a, { name: String(q.year), to: a[a.length - 1].to + q.v }], [{ name: "Today", to: today }]);
  const small = W < 480, H = small ? 230 : 300, T = 24, B = 26, gap = small ? 8 : 18, w = (W - gap * (cols.length - 1)) / cols.length, top = cols[cols.length - 1].to, Y = (v: number) => T + (H - T - B) * (1 - v / top);
  return (
    <div ref={box}><svg width={W} height={H} role="img" aria-label={`Bcf/d. ${cols.map((c) => `${c.name} ${c.to.toFixed(2)}`).join("; ")}`}>
      {cols.map((c, i) => { const x = i * (w + gap); return (
        <g key={c.name}>
          <rect x={x} y={Y(today)} width={w} height={Y(0) - Y(today)} fill={INK} data-v={today} />{i ? <rect x={x} y={Y(c.to)} width={w} height={Y(today) - Y(c.to) - 2} fill={RED} /> : null}
          <text x={x + w / 2} y={Y(c.to) - 7} textAnchor="middle" className="n" style={{ fontSize: small ? 12 : 14 }}>{c.to.toFixed(2)}</text>
          <text x={x + w / 2} y={H - 7} textAnchor="middle" className="g">{c.name}</text>
        </g>); })}
      {small ? null : [words.today.replace(/ or .*/, " or"), words.today.replace(/.* or /, "")].map((l, i) => <text key={l} x={9} y={Y(today) + 21 + i * 16} style={{ fill: "#fff" }}>{l}</text>)}
      <text x={small ? 0 : w + gap} y={small ? 12 : Y(cols[1].to) - 30} className="b" style={{ fill: RED, ...HALO }}>{words.built}</text>
    </svg></div>
  );
}

/** When the open questions are due: a bar a question, in the order of the page's calendar. */
export function Dates({ of }: { of: { from: string; to: string; when: string; text: string }[] }) {
  const [box, W] = useWidth<HTMLDivElement>(500);
  const day = (s: string) => Date.parse(`${s}T00:00:00Z`) / 864e5, a = day("2027-01-01"), z = day("2032-01-01"), X = (d: number) => ((W - 2) * (d - a)) / (z - a), row = 15, H = of.length * row + 28;
  return (
    <div ref={box}><svg width={W} height={H} role="img" aria-label={of.map((q) => `${q.when}: ${q.text.replace(/ \[.*$/, "")}`).join("; ")}>
      <rect x={0} y={20} width={X(day("2028-01-01"))} height={H - 20} fill="var(--fog)" />
      {[2027, 2028, 2029, 2030, 2031].map((y) => <g key={y}><text x={X(day(`${y}-01-01`)) + 1} y={12} className={y === 2027 ? "b" : "g"}>{y}</text><line x1={X(day(`${y}-01-01`)) + 0.5} x2={X(day(`${y}-01-01`)) + 0.5} y1={20} y2={H} stroke={HAIR} /></g>)}
      {of.map((q, i) => { const x1 = X(day(q.from)), x2 = X(day(q.to) + 1), w = Math.max(4, x2 - x1); return <rect key={q.text} x={x2 - w} y={25 + i * row} width={w} height={8} fill={q.to < "2028" ? RED : QUIET} />; })}
    </svg></div>
  );
}
