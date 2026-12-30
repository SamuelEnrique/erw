// Energy Research Warehouse (ERW) site, chain 1002 (session 44102): the paper's head and foot on an inside page, as the front page has them
// (chain 1001's front at pass 48, app/design/front/page.tsx on wip/c1001-front; the spec is docs/design/front_spec.md): the edition strip,
// the name in cardinal between two ears, the 3 px and 1 px rules with the sections centered under them, and at the foot a fog band with
// the page's own note over the cardinal card. An inside page sets the name smaller than the front does. Words and counts are the front's.
import type { ReactNode } from "react";
import count from "@/data/design1001/count.json";
import { todayPacific } from "@/lib/dailyrules";
import "./paper.css";

export const Mark = ({ color = "#8C1515", size = 15 }: { color?: string; size?: number }) => <svg viewBox="10 13 80 74" width={(size * 80) / 74} height={size} aria-hidden="true"><path fill={color} d="M10 13h80v17H10zM10 41.500h56v17H10zM10 70h80v17H10z" /></svg>;
const say = (iso: string) => new Intl.DateTimeFormat("en-GB", { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }).format(new Date(`${iso}T12:00:00Z`)).replace(/^(\w+) /, "$1, ");
/** the front page's sections, in its order */
const FRONT: [string, string][] = [["Prices", "/board"], ["The grid", "/grid"], ["Datacenters", "/cost-of-power"], ["Storage", "/storage"], ["Policy", "/policy"], ["Research", "/research"], ["Forecast", "/forecast"], ["Data", "/data"], ["About", "/about"]];
export type Section = { name: string; to: string; on?: boolean };

export function Masthead({ left, right, sections, under, bare }: { left?: ReactNode; right?: ReactNode; sections?: Section[]; under?: Section[]; bare?: boolean }) {
  const line = (of: Section[], name: string, c: "line" | "under") => <nav aria-label={name} className={`pm-${c}`}><ul>{of.map((q) => <li key={q.name}><a href={q.to} aria-current={q.on ? (c === "line" && under ? "true" : "page") : undefined}>{q.name}</a></li>)}</ul></nav>;
  return (
    <header className="paper-mast">
      <div className="pm-edition">
        <p><Mark /><span><i className="pm-far">Stanford, </i>{say(todayPacific())}</span></p>
        <p className="pm-far">{count.listed.toLocaleString("en-US")} tables, {Math.round(count.rows / 1e6)} million rows</p>
        <p>Every number has a source</p>
      </div>
      <div className="pm-names">
        <div className="pm-ear">{left ?? <p>The live, citable record of the US energy system, for those who buy, build, report on or study power</p>}</div>
        <a href="/" className="paper-name">Energy Research Warehouse</a>
        <div className="pm-ear pm-end">{right ?? (
          <form action="/ask" role="search"><label htmlFor="paper-q">Ask the warehouse</label><div><input id="paper-q" name="q" type="text" placeholder="Solar in Texas?" autoComplete="off" /><button type="submit">Ask</button></div></form>
        )}</div>
      </div>
      {bare ? null : line(sections ?? FRONT.map(([name, to]) => ({ name, to })), "Sections", "line")}
      {under && under.length > 1 ? line(under, "In this section", "under") : null}
    </header>
  );
}

export function Colophon({ children }: { children?: ReactNode }) {
  return (
    <footer className="colophon">
      {children ? <div className="pm-fog">{children}</div> : null}
      <div className="pm-card">
        <p><Mark color="#FFFFFF" size={26} /><span>The Energy Research Warehouse is the live, citable record of the US energy system.<small>Built at Stanford by Samuel Enrique Camacho, with Ben Domingue and Khalid Osman.</small></span></p>
        <nav aria-label="Foot"><a href="/data">Data and methods</a><a href="/terms">Terms</a><a href="/privacy">Privacy</a></nav>
      </div>
    </footer>
  );
}

