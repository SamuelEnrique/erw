// Energy Research Warehouse (ERW) site, chain 1002 (session 44000): the wrapper of the newspaper look (news.css says what it is). A page
// takes the look by wrapping what it draws in <News>; the site's own header and footer are not drawn on such a page, so the
// masthead (Masthead below) carries the way home. Plate is the one frame of a chart: a rule, what the reader is looking at,
// the unit, the drawing, the source. className: a second class on the wrapper (Look.tsx gives "look").
import type { ReactNode } from "react";
import { IBM_Plex_Mono, IBM_Plex_Sans, Source_Serif_4 } from "next/font/google";
import "./news.css";

const serif = Source_Serif_4({ variable: "--np-serif", subsets: ["latin"], axes: ["opsz"], style: ["normal", "italic"] });
const sans = IBM_Plex_Sans({ variable: "--np-sans", subsets: ["latin"], weight: ["400", "500", "600"] });
const mono = IBM_Plex_Mono({ variable: "--np-mono", subsets: ["latin"], weight: ["400", "500"] });

export function News({ children, name, className }: { children: ReactNode; name: string; className?: string }) {
  return <div className={`np ${className ? `${className} ` : ""}${serif.variable} ${sans.variable} ${mono.variable}`} data-design={name}>{children}</div>;
}

export function Plate({ title, unit, source, children, id, label, head }: { head?: boolean; title: ReactNode; unit?: ReactNode; source?: ReactNode; children: ReactNode; id?: string; label?: string }) {
  return (
    <figure className="plate" data-plate={id} aria-label={label}>
      <figcaption>
        {head ? <h2 className="plate-title">{title}</h2> : <p className="plate-title">{title}</p>}
        {unit ? <p className="plate-unit">{unit}</p> : null}
      </figcaption>
      <div style={{ marginTop: 14 }}>{children}</div>
      {source ? <p className="plate-src">{source}</p> : null}
    </figure>
  );
}
