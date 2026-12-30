// Chain 1001 (session 43500): a section page of the paper: the edition strip, the paper's name small over the section's own, and the foot. The grid page and the price board stand in it.
import { IBM_Plex_Mono, IBM_Plex_Sans, Source_Serif_4 } from "next/font/google";
import type { ReactNode } from "react";
import { todayPacific } from "@/lib/dailyrules";
import count from "@/data/design1001/count.json";
import "../front/front.css";
import "./sheet.css";

const serif = Source_Serif_4({ variable: "--f-serif", subsets: ["latin"], style: ["normal", "italic"], axes: ["opsz"] });
const sans = IBM_Plex_Sans({ variable: "--f-sans", subsets: ["latin"], weight: ["400", "500", "600"] });
const mono = IBM_Plex_Mono({ variable: "--f-mono", subsets: ["latin"], weight: ["400", "500"] });
const SECTIONS: [string, string][] = [["Prices", "/board"], ["The grid", "/grid"], ["Datacenters", "/cost-of-power"], ["Storage", "/storage"], ["Policy", "/policy"], ["Research", "/research"], ["Forecast", "/forecast"], ["Data", "/data"], ["About", "/about"]];
/** Design only: the two sections built as previews open each other, and the paper's name opens the front page's preview. */
const PREVIEW: Record<string, string> = { "/board": "/design/board", "/grid": "/design/grid" };
const MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"], WEEK = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
const Mark = ({ color = "#8C1515", size = 18 }: { color?: string; size?: number }) => <svg viewBox="10 13 80 74" width={(size * 80) / 74} height={size} aria-hidden="true"><path fill={color} d="M10 13h80v17H10zM10 41.500h56v17H10zM10 70h80v17H10z" /></svg>;
export const Note = ({ n }: { n: number }) => <sup><a href={`#note-${n}`} aria-label={`Note ${n}`}>{n}</a></sup>;

export function Sheet({ at, title, line, children, notes, tables }: { at: string; title: string; line: ReactNode; children: ReactNode; notes: ReactNode[]; tables: ReactNode }) {
  const t = todayPacific(), d = new Date(`${t}T12:00:00Z`);
  return (
    <div className={`front sheet ${serif.variable} ${sans.variable} ${mono.variable}`} data-design={at.slice(1)}>
      <a href="#lead" className="f-skip">Skip to the first story</a>
      <div className="f-wrap f-edition">
        <p><Mark size={15} /><span><i className="f-dl">Stanford, </i>{WEEK[d.getUTCDay()]}, {d.getUTCDate()} {MON[d.getUTCMonth()]} {d.getUTCFullYear()}</span></p>
        <p><span>{count.listed.toLocaleString("en-US")} tables<em>, {Math.round(count.rows / 1e6).toLocaleString("en-US")} million rows</em></span></p>
        <p>Every number has a source</p>
      </div>
      <header className="f-wrap s-mast">
        <a className="s-paper" href="/design/front">Energy Research Warehouse</a>
        <nav aria-label="Sections"><ul>{SECTIONS.map(([n, h]) => <li key={h}><a href={PREVIEW[h] ?? h} aria-current={h === at ? "page" : undefined}>{n}</a></li>)}</ul></nav>
        <h1>{title}</h1><p className="s-line">{line}</p>
      </header>
      {children}
      <footer>
        <div className="f-fog f-col"><div className="f-wrap">
          <section aria-labelledby="notes"><h2 id="notes">Sources and methods</h2>
            <ol>{notes.map((q, i) => <li key={i} id={`note-${i + 1}`}>{q}</li>)}</ol>
            <details className="f-tables"><summary>Tables and fine print</summary>{tables}</details>
          </section>
        </div></div>
        <div className="f-card"><div className="f-wrap"><p><Mark color="#FFFFFF" size={26} /><span>The Energy Research Warehouse is the live, citable record of the US energy system.<small>Built at Stanford by Samuel Enrique Camacho, with Ben Domingue and Khalid Osman.</small></span></p><nav aria-label="Foot"><a href="/data">Data and methods</a><a href="/terms">Terms</a><a href="/privacy">Privacy</a></nav></div></div>
      </footer>
    </div>
  );
}
