// Chain 1017 (session 49600): the page a card of the home page preview opens into. The card's plate grows into this page's head and its
// sentence into the headline (a view transition between the two documents, CSS only: home.css). One picture, one sentence, and here, where
// a reader has asked for it, the source in words. Only the cards the front page shows have a page: the day's chart and approved findings.
import type { CSSProperties } from "react";
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { IBM_Plex_Sans, Source_Serif_4 } from "next/font/google";
import { cards, day } from "../facts";
import { Foot, Head } from "../Head";
import { TONE } from "../pic";
import { Picture } from "../Picture";
import "../home.css";

const serif = Source_Serif_4({ variable: "--f-serif", subsets: ["latin"], style: ["normal", "italic"], axes: ["opsz"] });
const sans = IBM_Plex_Sans({ variable: "--f-sans", subsets: ["latin"], weight: ["400", "500", "600"] });

export const dynamicParams = false;
export function generateStaticParams() { return cards.map((c) => ({ id: c.id })); }
export const metadata: Metadata = { title: { absolute: "Energy Research Warehouse" }, robots: { index: false, follow: false } };

const FRONT = "/design/home";
const vars = (o: Record<string, string | number>) => o as CSSProperties;

export default async function CardPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params, at = cards.findIndex((c) => c.id === id);
  if (at < 0) notFound();
  const c = cards[at], next = cards[(at + 1) % cards.length];
  return (
    <div className={`hp hp-article ${serif.variable} ${sans.variable}`} data-design="home-card">
      <Head home={FRONT} />
      <div className="ha-main">
        <div className={`ha-band hc-l hc-${TONE[at] ?? "paper"}`}>
          <div className="ha-plate hc-plate" style={vars({ viewTransitionName: `hp-${c.id}` })}><Picture pic={c.pic} /></div>
        </div>
        <article className="ha-text">
          <p className="ha-date"><time dateTime={c.date}>{day(c.date)} {c.date.slice(0, 4)}</time></p>
          <h1 className="ha-say" style={vars({ viewTransitionName: `hp-say-${c.id}` })}>{c.sentence}</h1>
          {c.source.note && <p className="ha-note">{c.source.note}</p>}
          <dl className="ha-facts">
            <dt>Publisher</dt><dd>{c.source.name}</dd>
            <dt>{c.source.tables.length > 1 ? "Tables" : "Table"}</dt><dd>{c.source.tables.map((t) => <code key={t}>{t}</code>)}</dd>
            <dt>Read</dt><dd>{c.source.read}</dd>
          </dl>
          <nav className="ha-on" aria-label="More">
            <a href={FRONT}>Front page</a>
            <a href={next.href}>Next</a>
          </nav>
        </article>
      </div>
      <Foot />
    </div>
  );
}
