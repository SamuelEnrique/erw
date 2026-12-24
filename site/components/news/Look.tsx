// Energy Research Warehouse (ERW) site, chain 1002 (session 44020): a tool's own page in the newspaper look, for Samuel's pick. The tool
// is the live one, imported whole (its words, figures and controls are not touched); this file puts the paper around it: the
// masthead, the line of sections, and the colophon. How a tool's type, rules, fields and charts are set in the look is in
// look.css, scoped to .np.look. Only the preview routes under app/design/look/ use it. No page of the site changes, and an address
// with no line in lib/release.ts is in review, so a visitor sees the in-review page there.
import type { ReactNode } from "react";
import { News } from "./News";
import "./look.css";

/** the tools set in the look so far, by the section of the paper each stands in: a tool is added here with its route */
export const SECTIONS: { name: string; of: { to: string; name: string }[] }[] = [
  { name: "At home", of: [{ to: "ev", name: "Your family's EV" }] },
];

export function Look({ at, children }: { at: string; children: ReactNode }) {
  return (
    <News name={`look-${at}`} className="look">
      <header className="paper-mast">
        <a href="/" className="paper-name">Energy Research Warehouse</a>
        <p className="paper-line"><span>The record of the US energy system, with a source under every figure</span></p>
        <nav aria-label="Sections">{SECTIONS.flatMap((s) => s.of).map((t) => <a key={t.to} href={`/design/look/${t.to}`} aria-current={t.to === at ? "page" : undefined}>{t.name}</a>)}</nav>
      </header>
      {children}
      <footer className="colophon">
        <p className="paper-name">Energy Research Warehouse</p>
        <p>Every number on this page is read from the warehouse&rsquo;s own tables, and names the table it came from. Set in Source Serif 4, IBM Plex Sans and IBM Plex Mono.</p>
        <p><a href="/data">Data and methods</a> <a href="/terms">Terms</a> <a href="/privacy">Privacy</a></p>
      </footer>
    </News>
  );
}
