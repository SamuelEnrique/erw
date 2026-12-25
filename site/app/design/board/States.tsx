"use client";
// Chain 1001 (session 43700): what each state pays, one price at a time: every state a square about where it lies, darker the more it pays. A square opens the state's history.
import { useState } from "react";
import type { Measure, Tile } from "./facts";
import { say, unitWords } from "./words";

/** Fog to cardinal by rank, so that one far state does not leave the rest one colour. */
const SHADE = ["#F1ECDF", "#E6D3C4", "#D9AFA2", "#C27C74", "#A64845", "#8C1515"];
const Row = ({ t, name, u }: { t: Tile; name: string; u: string }) => <li><button type="button" data-price={t.id}><span>{name}{t.t && <small>{t.t.replace("*", "")}</small>}</span><b>{say(t.v, u)}</b></button></li>;
export function States({ list, names }: { list: Measure[]; names: Record<string, [string, number, number]> }) {
  const [key, setKey] = useState(list[0].key), m = list.find((x) => x.key === key)!, groups = [...new Set(list.map((x) => x.group))], n = m.tiles.length;
  const shade = (i: number) => Math.min(SHADE.length - 1, Math.floor(((n - 1 - i) / n) * SHADE.length)), at = Object.fromEntries(m.tiles.map((t, i) => [t.st, { t, k: shade(i) }]));
  const edge = SHADE.map((_, k) => m.tiles.filter((_, i) => shade(i) === k).map((t) => t.v)), short = (v: number) => say(v, m.u).replace(/[$\u00a2]/g, "");
  return (
    <div className="t-all">
      <div className="t-pick">{groups.map((g) => <div key={g}><h3>{g}</h3><ul>{list.filter((x) => x.group === g).map((x) => <li key={x.key}><button type="button" aria-pressed={x.key === key} onClick={() => setKey(x.key)}>{x.name}</button></li>)}</ul></div>)}</div>
      <figure className="t-map">
        <figcaption><b>The price of {m.long}</b><span>{unitWords(m.u).replace(/^a /, m.u === "cents" ? "cents a " : "dollars a ")}, {m.t}</span></figcaption>
        <ol>{Object.entries(names).map(([st, [name, x, y]]) => { const c = at[st]; return <li key={st} style={{ gridColumn: x + 1, gridRow: y + 1 }}>{c ? <button type="button" data-price={c.t.id} title={`${name}: ${say(c.t.v, m.u)}${c.t.t ? `, ${c.t.t.replace("*", "")}` : ""}`} style={{ background: SHADE[c.k], color: c.k > 2 ? "#FFFFFF" : undefined }}><small>{st}{c.t.t && "\u2020"}</small><b>{short(c.t.v)}</b></button> : <span title={`${name}: no price held`}><small>{st}</small></span>}</li>; })}</ol>
        <ul className="t-key" aria-hidden="true">{edge.map((v, k) => v.length > 0 && <li key={k}><i style={{ background: SHADE[k] }} />{short(Math.min(...v))} to {short(Math.max(...v))}</li>)}</ul>
        {(m.tiles.some((t) => t.t) || n < 51) && <p className="f-src">{m.tiles.some((t) => t.t) && <>&dagger; An older figure: point at the square, or open it, for its date. </>}{n < 51 && <>A pale square: no price held.</>}</p>}
      </figure>
      <div className="t-ends">
        {m.us && <ul className="t-us"><Row u={m.u} t={m.us} name="United States" /></ul>}
        <h4>Highest</h4><ol>{m.tiles.slice(0, 5).map((t) => <Row key={t.id} u={m.u} t={t} name={names[t.st][0]} />)}</ol>
        <h4>Lowest</h4><ol>{m.tiles.slice(-5).reverse().map((t) => <Row key={t.id} u={m.u} t={t} name={names[t.st][0]} />)}</ol>
        {m.wider.length > 0 && <details><summary>By region</summary><ul>{m.wider.map((t) => <Row key={t.id} u={m.u} t={t} name={t.st} />)}</ul></details>}
      </div>
    </div>
  );
}
