// Chain 1017 (session 49600): the small mark beside a figure and the source card it opens. A plain card of this page's own (chain 1016's
// citation card replaces it later). The browser's own popover: no script, closes with Escape or a click elsewhere, and the page never
// spends a word on a source until a reader asks for it.
import type { CSSProperties } from "react";
import type { SourceInfo } from "./pic";

const anchor = (id: string) => `--src-${id.replace(/[^a-zA-Z0-9]/g, "-")}`;

/** The mark alone: a footnote's asterisk, set after the figure it answers for. */
export function SourceMark({ id, what }: { id: string; what: string }) {
  return (
    <button type="button" className="hp-mark" popoverTarget={`src-${id}`} aria-label={`Source: ${what}`} style={{ ["anchorName" as string]: anchor(id) } as CSSProperties}>
      <svg viewBox="0 0 12 12" width="12" height="12" aria-hidden="true"><path d="M6 1.200v9.600M1.840 3.600l8.320 4.800M1.840 8.400l8.320-4.800" /></svg>
    </button>
  );
}

/** The card alone, for a mark that stands somewhere a card may not (inside a headline). */
export function SourceCard({ id, what, info, when }: { id: string; what: string; info: SourceInfo; when?: string }) {
  return (
    <div popover="auto" id={`src-${id}`} className="hp-source" style={{ ["positionAnchor" as string]: anchor(id) } as CSSProperties}>
      <p className="s-what">{what}</p>
      <p className="s-name">{info.name}</p>
      {info.note && <p className="s-note">{info.note}</p>}
      <dl>
        <dt>{info.tables.length > 1 ? "Tables" : "Table"}</dt><dd>{info.tables.flatMap((t, i) => [i > 0 ? ", " : null, <code key={t}>{t}</code>])}</dd>
        <dt>{when ? "As of" : "Read"}</dt><dd>{when ?? info.read}</dd>
      </dl>
      <p className="s-links"><a href="/data">Data and methods</a><a href="/data/licenses">Licenses</a></p>
    </div>
  );
}

export function Source({ id, what, info, when }: { id: string; what: string; info: SourceInfo; when?: string }) {
  return <><SourceMark id={id} what={what} /><SourceCard id={id} what={what} info={info} when={when} /></>;
}
