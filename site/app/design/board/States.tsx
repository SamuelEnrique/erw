"use client";
// Chain 1001 (session 43700): what each state pays, one price at a time: every state a square about where it lies, darker the more it pays. A square opens the state's history.
import { useState, type ReactNode } from "react";
import type { Measure, Tile } from "./facts";
import { say, unitWords } from "./words";

/** Light to dark at five round prices, about a sixth of the states between each, so that one far state does not leave the rest one colour and one price has one colour. */
const SHADE = ["#ECE7DA", "#CBD6D3", "#9DBBC1", "#6A9AA8", "#3A7488", "#17495A"];
const round = (v: number) => { const p = 10 ** (Math.floor(Math.log10(Math.abs(v) || 1)) - 1); return Number((Math.round(v / p) * p).toPrecision(3)); };
const Row = ({ t, name, u }: { t: Tile; name: string; u: string }) => <li><button type="button" data-price={t.id}><span>{name}{t.t && <small>{t.t.replace("*", "")}</small>}</span><b>{say(t.v, u)}</b></button></li>;
export function States({ list, names, children }: { list: Measure[]; names: Record<string, [string, number, number]>; children: ReactNode }) {
  const [key, setKey] = useState(list[0].key), m = list.find((x) => x.key === key)!, groups = [...new Set(list.map((x) => x.group))], n = m.tiles.length;
  const seen = (v: number) => Number(say(v, m.u).replace(/[$\u00a2,]/g, "").replace("\u2212", "-")), up = m.tiles.map((t) => seen(t.v)).sort((a, b) => a - b), cuts = [...new Set([1, 2, 3, 4, 5].map((k) => round(up[Math.floor((k * n) / 6)])))].filter((c) => c > up[0]);
  const shade = (v: number) => cuts.filter((c) => seen(v) >= c).length, at = Object.fromEntries(m.tiles.map((t) => [t.st, { t, k: shade(t.v) }]));
  const short = (v: number) => say(v, m.u).replace(/[$\u00a2]/g, "");
  return (
    <><header className="b-head"><p className="f-kicker">State by state</p><h2 id="states" className="f-head2">{m.head}</h2>{children}</header>
    <div className="t-all">
      <div className="t-pick">{groups.map((g) => <div key={g}><h3>{g}</h3><ul>{list.filter((x) => x.group === g).map((x) => <li key={x.key}><button type="button" aria-pressed={x.key === key} onClick={() => setKey(x.key)}>{x.name}</button></li>)}</ul></div>)}</div>
      <figure className="t-map">
        <figcaption><b>The price of {m.long}</b><span>{unitWords(m.u).replace(/^a /, m.u === "cents" ? "cents a " : "dollars a ")}, {m.t}</span></figcaption>
        <ol>{Object.entries(names).map(([st, [name, x, y]]) => { const c = at[st]; return <li key={st} style={{ gridColumn: x + 1, gridRow: y + 1 }}>{c ? <button type="button" data-price={c.t.id} title={`${name}: ${say(c.t.v, m.u)}${c.t.t ? `, ${c.t.t.replace("*", "")}` : ""}`} style={{ background: SHADE[c.k], color: c.k > 3 ? "#FFFFFF" : undefined }}><small>{st}{c.t.t && "\u2020"}</small><b>{short(c.t.v)}</b></button> : <span title={`${name}: no price held`}><small>{st}</small></span>}</li>; })}</ol>
        <ul className="t-key" aria-hidden="true">{[...cuts, null].map((c, k) => <li key={k}><i style={{ background: SHADE[k] }} />{k === 0 ? `under ${cuts[0]}` : c === null ? `${cuts[k - 1]} and over` : `${cuts[k - 1]} to ${c}`}</li>)}</ul>
        {(m.tiles.some((t) => t.t) || n < 51) && <p className="f-src">{m.tiles.some((t) => t.t) && <>&dagger; An older figure: point at the square, or open it, for its date. </>}{n < 51 && <>A pale square: no price held.</>}</p>}
      </figure>
      <div className="t-ends">
        {m.us && <ul className="t-us"><Row u={m.u} t={m.us} name="United States" /></ul>}
        <h4>Highest</h4><ol>{m.tiles.slice(0, 5).map((t) => <Row key={t.id} u={m.u} t={t} name={names[t.st][0]} />)}</ol>
        <h4>Lowest</h4><ol>{m.tiles.slice(-5).reverse().map((t) => <Row key={t.id} u={m.u} t={t} name={names[t.st][0]} />)}</ol>
        {m.wider.length > 0 && <details><summary>By region</summary><ul>{m.wider.map((t) => <Row key={t.id} u={m.u} t={t} name={t.st} />)}</ul></details>}
      </div>
    </div></>
  );
}
