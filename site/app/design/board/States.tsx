"use client";
// Chain 1001 (session 43700): what each state pays, one price at a time: every state a square about where it lies, darker the more it pays. A square opens the state's history.
import { useState, type ReactNode } from "react";
import type { Measure, Tile } from "./facts";
import { say, unitWords } from "./words";

/** Light to dark in even, round steps from the lowest price; the last colour is every price beyond them. */
const SHADE = ["#E3EAEA", "#C6D9DD", "#A3C2CB", "#7BA8B9", "#3F778F", "#1F5468", "#0A2733"];
const even = (up: number[]) => { const lo = up[0], hi = up[Math.floor(0.88 * (up.length - 1))], raw = (hi - lo) / 5 || 1, p = 10 ** Math.floor(Math.log10(raw)), s = [1, 1.5, 2, 2.5, 3, 4, 5, 10].find((k) => k * p >= raw * 0.98)! * p, a = Math.floor(lo / s + 1e-9) + 1; return [0, 1, 2, 3, 4, 5].map((k) => Number(((a + k) * s).toPrecision(4))); };
const Row = ({ t, name, u }: { t: Tile; name: string; u: string }) => <li><button type="button" data-price={t.id}><span>{name}{t.t && <small>{t.t.replace("*", "")}</small>}</span><b>{say(t.v, u)}</b></button></li>;
export function States({ list, names, children }: { list: Measure[]; names: Record<string, [string, number, number]>; children: ReactNode }) {
  const [key, setKey] = useState(list[0].key), m = list.find((x) => x.key === key)!, groups = [...new Set(list.map((x) => x.group))], n = m.tiles.length;
  const seen = (v: number) => Number(say(v, m.u).replace(/[$\u00a2,]/g, "").replace("\u2212", "-")), fresh = m.tiles.filter((t) => !t.t), up = (fresh.length > 6 ? fresh : m.tiles).map((t) => seen(t.v)).sort((a, b) => a - b), cuts = even(up).filter((c) => c <= up[up.length - 1]);
  const shade = (v: number) => cuts.filter((c) => seen(v) >= c).length, at = Object.fromEntries(m.tiles.map((t) => [t.st, { t, k: shade(t.v) }]));
  const unit = (c: number) => (m.u === "cents" ? `${c}\u00a2` : `$${c}`), short = (v: number) => say(v, m.u).replace(/[$\u00a2]/g, "");
  return (
    <div className="t-all"><header className="b-head"><p className="f-kicker">State by state</p><h2 id="states" className="f-head2">{m.head}</h2><p className="f-text">{/^[A-Z][a-z]+( \d{4})?$/.test(m.t) ? `Averages for ${m.t}` : `Prices of ${m.t}`}{m.old && (m.group === "Heating" ? ", the newest held. EIA\u2019s survey runs from October to March; its later weeks are not in yet" : ", the newest held")}.</p>{children}</header>
      <label className="t-choose"><span>Show the price of</span><select value={key} onChange={(e) => setKey(e.target.value)}>{groups.map((g) => <optgroup key={g} label={g}>{list.filter((x) => x.group === g).map((x) => <option key={x.key} value={x.key}>{x.name}</option>)}</optgroup>)}</select></label>
      <div className="t-pick">{groups.map((g) => <div key={g}><h3>{g}</h3><ul>{list.filter((x) => x.group === g).map((x) => <li key={x.key}><button type="button" aria-pressed={x.key === key} onClick={() => setKey(x.key)}>{x.name}</button></li>)}</ul></div>)}</div>
      <figure className="t-map">
        <figcaption><b>The price of {m.long}</b><span>{unitWords(m.u).replace(/^a\s/, m.u === "cents" ? "cents a " : "dollars a ")}, {m.t}</span></figcaption>
        <ol>{Object.entries(names).map(([st, [name, x, y]]) => { const c = at[st]; return <li key={st} style={{ gridColumn: x + 1, gridRow: y + 1 }}>{c ? <button type="button" className={c.t.t ? "t-was" : undefined} data-price={c.t.id} title={`${name}: ${say(c.t.v, m.u)}${c.t.t ? `, ${c.t.t.replace("*", "")}` : ""}`} style={c.t.t ? undefined : { background: SHADE[c.k], color: c.k > 3 ? "#FFFFFF" : undefined }}><small>{st}{c.t.t && "\u2020"}</small><b>{short(c.t.v)}</b></button> : <span title={`${name}: no price held`}><small>{st}</small></span>}</li>; })}</ol>
        <ul className="t-key" aria-hidden="true">{[...cuts, null].map((c, k) => <li key={k}><i style={{ background: SHADE[k] }} />{k === 0 ? `under ${unit(cuts[0])}` : c === null ? `${unit(cuts[k - 1])} and over` : `${unit(cuts[k - 1])} to ${unit(c)}`}</li>)}{m.tiles.some((t) => t.t) && <li><i className="t-was" />older</li>}</ul>
        {(m.tiles.some((t) => t.t) || n < 51) && <p className="f-src">{m.tiles.some((t) => t.t) && <>&dagger; An older figure: {m.tiles.filter((t) => t.t).map((t) => `${names[t.st][0]}, ${t.t!.replace("*", "")}`).join("; ")}. </>}{n < 51 && <>A pale square: no price held.</>}</p>}
      </figure>
      <div className="t-ends">
        <div><h4>Highest</h4><ol>{m.tiles.slice(0, 5).map((t) => <Row key={t.id} u={m.u} t={t} name={names[t.st][0]} />)}</ol></div>
        <div><h4>Lowest</h4><ol>{m.tiles.slice(-5).reverse().map((t) => <Row key={t.id} u={m.u} t={t} name={names[t.st][0]} />)}</ol></div>
        <div>{m.us && <><h4>The country</h4><ul><Row u={m.u} t={m.us} name="United States" /></ul></>}
        {m.wider.length > 0 && <details><summary>By region</summary><ul>{m.wider.map((t) => <Row key={t.id} u={m.u} t={t} name={t.st} />)}</ul></details>}</div>
      </div>
    </div>
  );
}
