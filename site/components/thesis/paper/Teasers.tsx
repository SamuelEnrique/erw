"use client";
// Energy Research Warehouse (ERW) site, chain 1002 (session 44011): the small drawings on the Thesis Builder landing page, one for each
// page of the sample, drawn from the same figures as the page itself (lib/thesis/paper.ts, data/thesis/*.pages.json). Each is
// the page's own argument, so no two are the same kind of drawing.
import { useWidth } from "@/components/svgchart";

const INK = "var(--ink)", RED = "var(--cardinal)", HALO = { paintOrder: "stroke", stroke: "#fff", strokeWidth: 5 } as const;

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
      {small ? <text x={9} y={Y(0) - 10} style={{ fill: "#fff" }}>{words.today}</text> : [words.today.replace(/ or .*/, " or"), words.today.replace(/.* or /, "")].map((l, i) => <text key={l} x={9} y={Y(today) + 21 + i * 16} style={{ fill: "#fff" }}>{l}</text>)}
      <text x={w + gap} y={Y(cols[1].to) - (small ? 24 : 30)} className="b" style={{ fill: RED, ...HALO }}>{words.built}</text>
    </svg></div>
  );
}
