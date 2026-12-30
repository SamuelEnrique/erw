"use client";
// Energy Research Warehouse (ERW) site, chain 1002 (session 44011): the small drawings on the Thesis Builder landing page, one for each
// page of the sample, drawn from the same figures as the page itself (lib/thesis/paper.ts, data/thesis/*.pages.json). Each is
// the page's own argument, so no two are the same kind of drawing.
import { useWidth } from "@/components/svgchart";

const INK = "var(--ink)", RED = "var(--cardinal)";

/** What the country can make, year by year, if everything being built is built: today's part under each year's. */
export function Steps({ today, years, words }: { today: number; years: { year: number; v: number }[]; words: { today: string; built: string; by: string; after: string } }) {
  const [box, W] = useWidth<HTMLDivElement>(700);
  const cols = years.reduce<{ name: string; to: number }[]>((a, q) => [...a, { name: String(q.year), to: a[a.length - 1].to + q.v }], [{ name: "Today", to: today }]);
  const small = W < 480, H = small ? 230 : 300, T = 24, B = 26, gap = small ? 8 : 18, w = (W - gap * (cols.length - 1)) / cols.length, top = cols[cols.length - 1].to, Y = (v: number) => T + (H - T - B) * (1 - v / top);
  return (
    <div ref={box}><svg width={W} height={H} role="img" aria-label={`Bcf/d. ${cols.map((c) => `${c.name} ${c.to.toFixed(2)}`).join("; ")}`}>
      {cols.map((c, i) => { const x = i * (w + gap); return (
        <g key={c.name}>
          <rect x={x} y={Y(today)} width={w} height={Y(0) - Y(today)} fill={INK} data-v={today} />{i ? <rect x={x + 0.8} y={Y(c.to) + 0.8} width={w - 1.6} height={Y(today) - Y(c.to) - 0.8} fill={RED} /> : null}
          <text x={x + w / 2} y={Y(c.to) - 7} textAnchor="middle" className="n" style={{ fontSize: small ? 12 : 14 }}>{c.to.toFixed(2)}</text>
          <text x={x + w / 2} y={H - 7} textAnchor="middle" className="g">{c.name}</text>
        </g>); })}
      <line x1={w + gap} x2={W} y1={Y(cols[1].to)} y2={Y(cols[1].to)} stroke="#fff" strokeWidth="1.5" /><line x1={w + gap} x2={W} y1={Y(cols[1].to)} y2={Y(cols[1].to)} stroke={INK} strokeWidth="1.5" strokeDasharray="3 3" />
      {small ? null : [words.today.replace(/ or .*/, " or"), words.today.replace(/.* or /, "")].map((l, i) => <text key={l} x={9} y={Y(today) + 21 + i * 16} style={{ fill: "#fff" }}>{l}</text>)}
      {small ? null : <g><text x={W - w + 9} y={Y(top) + 21} style={{ fill: "#fff" }}><tspan className="n">{(top - cols[1].to).toFixed(2)}</tspan> {words.after}</text><text x={W - w + 9} y={Y(cols[1].to) + 21} style={{ fill: "#fff" }}><tspan className="n">{(cols[1].to - today).toFixed(2)}</tspan> {words.by}</text></g>}
    </svg>{small ? <p className="steps-key"><span><i data-c="ink" />{words.today}</span><span><i style={{ background: RED }} />{words.built}: {(cols[1].to - today).toFixed(2)} {words.by}, {(top - cols[1].to).toFixed(2)} {words.after}</span></p> : null}</div>
  );
}
