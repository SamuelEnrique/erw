// Energy Research Warehouse (ERW) site, chain 1002 (session 44020): a tool's own page in the newspaper look, for Samuel's pick. The tool
// is the live one, imported whole (its words, figures and controls are not touched); this file puts the paper around it: the
// masthead, the sections, and the colophon, which since session 44102 are the front page's (Paper.tsx). How a tool's type, rules, fields and
// charts are set in the look is in look.css, scoped to .np.look. Only the preview routes under app/design/look/ use it. No page of the site
// changes, and an address with no line in lib/release.ts is in review, so a visitor sees the in-review page there.
import type { ReactNode } from "react";
import { Choices } from "./Choices";
import { News } from "./News";
import { Colophon, Masthead } from "./Paper";
import "./look.css";

/** the front page's sections, each with the tools set in the look that stand in it; the last three have none and open the site's own pages */
export const SECTIONS: { name: string; to?: string; of: [to: string, name: string][] }[] = [
  { name: "Prices", of: [["prices", "Prices"], ["generators", "What a generator earns"], ["ev", "The family EV"]] },
  { name: "The grid", of: [["grid", "The grid"], ["curtailment", "Curtailment"], ["queue", "The queue"], ["map", "The map"]] },
  { name: "Datacenters", of: [["datacenters", "Datacenters"], ["companies", "Companies"]] },
  { name: "Storage", of: [["storage", "Storage"], ["batteries", "Batteries"], ["home-battery", "The home battery"]] },
  { name: "Policy", of: [["policy", "Policy"]] },
  { name: "Research", of: [["research", "Research"], ["ask", "Ask"]] },
  { name: "Forecast", to: "/forecast", of: [] }, { name: "Data", to: "/data", of: [] }, { name: "About", to: "/about", of: [] },
];
const at_ = (to: string) => `/design/look/${to}`;

export function Look({ at, children }: { at: string; children: ReactNode }) {
  const here = SECTIONS.find((s) => s.of.some(([to]) => to === at));
  return (
    <News name={`look-${at}`} className="look">
      <Masthead sections={SECTIONS.map((s) => ({ name: s.name, to: s.to ?? at_(s.of[0][0]), on: s === here }))} under={here?.of.map(([to, name]) => ({ name, to: at_(to), on: to === at }))} />
      {children}
      <Choices />
      <Colophon><p className="pm-fog-head">Sources and methods</p><p>Every number on this page is read from the warehouse&rsquo;s own tables, and names the table it came from. Set in Source Serif 4, IBM Plex Sans and IBM Plex Mono.</p></Colophon>
    </News>
  );
}
