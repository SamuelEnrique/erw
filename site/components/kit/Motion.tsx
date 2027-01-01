// Session 49502 (chain 1016): the kit's five motion pieces. The movement is in kit.css and is CSS alone; these components write the marks
// it moves, on the server, and send no script. `still` shows a piece's reduced-motion twin to anyone: the finished picture at once.
// A piece must not stand inside a box that scrolls on its own: the trigger then watches that box and not the page (kit.css).
import type { CSSProperties, ReactNode } from "react";
import "./kit.css";

const css = (o: Record<string, string | number>) => o as CSSProperties;
const still = (on?: boolean) => (on ? "" : undefined);

/** A number that counts up once. value is the figure; what stands at the end is its own text, never what the animation reached. */
export function CountUp({ value, decimals = 0, before = "", after = "", still: s }: { value: number; decimals?: 0 | 1 | 2 | 3; before?: string; after?: string; still?: boolean }) {
  const ten = 10 ** decimals, whole = Math.round(Math.abs(value) * ten), head = Math.floor(whole / ten), groups = Math.max(1, Math.ceil(String(head).length / 3));
  const text = (whole / ten).toLocaleString("en-US", { minimumFractionDigits: decimals, maximumFractionDigits: decimals }), pre = `${whole > 0 && value < 0 ? "\u2212" : ""}${before}`;
  // it starts at the first number with as many groups of digits, so no count opens on "0,000,012"
  const from = groups > 1 ? 1000 ** (groups - 1) * ten : 0;
  return (
    <span className="k-once" data-kit="count" data-still={still(s)} style={{ display: "inline-block" }}>
      <span className="k-count" style={css({ "--k-from": from, "--k-to": whole })}>
        <span className="k-real">{pre}{text}{after}</span>
        {!s && whole < 2 ** 31 && <span className="k-roll" aria-hidden="true">
          {pre && <i data-t={pre} />}
          {Array.from({ length: groups }, (_, i) => groups - 1 - i).map((g) => <span key={g}><i style={css({ "--k-d": 1000 ** g * ten, "--k-m": 1000 })} data-p={g === groups - 1 ? undefined : 3} />{g > 0 && <i data-t="," />}</span>)}
          {decimals > 0 && <><i data-t="." /><i style={css({ "--k-d": 1, "--k-m": ten })} data-p={decimals > 1 ? decimals : undefined} /></>}
          {after && <i data-t={after} />}
        </span>}
      </span>
    </span>);
}

/** Any chart that draws itself once: give its marks the classes k-line, k-bar (with --k-i, its place in the row) and k-after. */
export function Drawn({ children, still: s, className }: { children: ReactNode; still?: boolean; className?: string }) {
  return <div className={`k-once${className ? ` ${className}` : ""}`} data-kit="chart" data-still={still(s)}>{children}</div>;
}

/** A line over time, drawn from the left. days and values are the table's own; a day not held breaks nothing, for x is the calendar. */
export function DrawnLine({ days, values, words, say, still: s }: { days: string[]; values: number[]; words: string; say: (v: number) => string; still?: boolean }) {
  const t = days.map((d) => Date.parse(d)), t0 = t[0], t1 = t[t.length - 1], lo = Math.min(...values), hi = Math.max(...values), pad = (hi - lo || 1) * 0.08;
  const x = (i: number) => (1000 * (t[i] - t0)) / (t1 - t0 || 1), y = (v: number) => 300 - (300 * (v - lo + pad)) / (hi - lo + 2 * pad), last = values.length - 1;
  const day = (d: string) => new Date(`${d.slice(0, 10)}T12:00:00Z`).toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric", timeZone: "UTC" });
  return (
    <Drawn still={s} className="k-chart">
      <div style={{ position: "relative" }}>
        <svg viewBox="0 0 1000 300" preserveAspectRatio="none" width="100%" height="200" role="img" aria-label={words} style={{ display: "block", overflow: "visible" }}>
          {[lo, hi].map((v) => <line key={v} x1="0" x2="1000" y1={y(v)} y2={y(v)} stroke="#D9D3C5" vectorEffect="non-scaling-stroke" />)}
          <path className="k-line" d={values.map((v, i) => `${i ? "L" : "M"}${x(i).toFixed(1)},${y(v).toFixed(1)}`).join("")} />
          {values.map((v, i) => { const a = i ? (x(i - 1) + x(i)) / 2 : 0, b = i < last ? (x(i) + x(i + 1)) / 2 : 1000; return <rect key={days[i]} x={a} y="0" width={b - a} height="300" fill="transparent"><title>{`${day(days[i])}: ${say(v)}`}</title></rect>; })}
        </svg>
        {[[hi, "-1.35em"], [lo, "0.2em"]].map(([v, up]) => <span key={String(v)} aria-hidden="true" style={{ position: "absolute", left: 0, top: `calc(${y(Number(v)) / 3}% + ${up})`, fontSize: 12, lineHeight: 1.1, pointerEvents: "none" }}>{say(Number(v))}</span>)}
        <span className="k-after" aria-hidden="true" style={{ position: "absolute", right: -4, top: `calc(${y(values[last]) / 3}% - 4px)`, width: 8, height: 8, background: "#8C1515", borderRadius: "50%", pointerEvents: "none" }} />
      </div>
      <p aria-hidden="true" style={{ display: "flex", justifyContent: "space-between", margin: "20px 0 0", fontSize: 12 }}><span>{day(days[0])}</span><span>{day(days[last])}</span></p>
    </Drawn>);
}

/** Bars that grow from their foot, one after another, the one the words are about in cardinal. */
export function DrawnBars({ bars, hot, words, say, still: s }: { bars: { name: string; value: number }[]; hot?: string; words: string; say: (v: number) => string; still?: boolean }) {
  const top = Math.max(...bars.map((b) => b.value)), w = 100 / bars.length;
  if (bars.some((b) => b.value < 0)) throw new Error("DrawnBars: a bar below zero has no foot to grow from");
  return (
    <Drawn still={s} className="k-chart">
      <svg viewBox="0 0 100 60" preserveAspectRatio="none" width="100%" height="160" role="img" aria-label={words} style={{ display: "block" }}>
        {bars.map((b, i) => <rect key={b.name} className={b.name === hot ? "k-bar k-hot" : "k-bar"} x={i * w + w * 0.08} width={w * 0.84} y={60 - (60 * b.value) / top} height={(60 * b.value) / top} style={css({ "--k-i": i })}><title>{`${b.name}: ${say(b.value)}`}</title></rect>)}
      </svg>
      <p aria-hidden="true" style={{ display: "grid", gridTemplateColumns: `repeat(${bars.length}, minmax(0, 1fr))`, margin: "4px 0 0", fontSize: 12, textAlign: "center" }}>{bars.map((b, i) => <span key={b.name} className={bars.length > 8 && (bars.length - 1 - i) % 2 ? "k-odd" : undefined}>{b.name}</span>)}</p>
    </Drawn>);
}

/** A card that lifts under the pointer and opens into its page. `name` is on the card's title here and, as view-transition-name, on the
 *  page's own title there; a name stands once on a page. A plain link: the browser carries the title over only on a full page load. */
export function LiftCard({ href, title, children, name, still: s }: { href: string; title: ReactNode; children?: ReactNode; name?: string; still?: boolean }) {
  return <a href={href} className="k-lift" data-kit="card" data-still={still(s)}><strong style={{ display: "block", font: "inherit", fontFamily: "var(--f-serif, var(--font-serif, Georgia)), serif", fontSize: 20, lineHeight: 1.2, ...(name && !s ? { viewTransitionName: name } : {}) }}>{title}</strong>{children}</a>;
}

/** What it holds rises into place once, as a reader scrolls to it. */
export function Enter({ children, still: s }: { children: ReactNode; still?: boolean }) {
  return <div className="k-once" data-kit="enter" data-still={still(s)}><div className="k-enter">{children}</div></div>;
}
