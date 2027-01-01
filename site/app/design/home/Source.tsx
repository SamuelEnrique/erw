// Chain 1017 (session 49600): the small mark beside a figure and the source card it opens. A plain card of this page's own (chain 1016's
// citation card replaces it later). The browser's own popover: no script, closes with Escape or a click elsewhere, and the page never
// spends a word on a source until a reader asks for it.
import type { CSSProperties } from "react";
import type { SourceInfo } from "./pic";

export function Source({ id, what, info, when }: { id: string; what: string; info: SourceInfo; when?: string }) {
  const name = `--src-${id.replace(/[^a-zA-Z0-9]/g, "-")}`;
  return (
    <>
      <button type="button" className="hp-mark" popoverTarget={`src-${id}`} aria-label={`Source: ${what}`} style={{ ["anchorName" as string]: name } as CSSProperties}>
        <svg viewBox="0 0 12 12" width="12" height="12" aria-hidden="true"><circle cx="6" cy="6" r="4.500" /></svg>
      </button>
      <div popover="auto" id={`src-${id}`} className="hp-source" style={{ ["positionAnchor" as string]: name } as CSSProperties}>
        <p className="s-what">{what}</p>
        <p className="s-name">{info.name}</p>
        {info.note && <p className="s-note">{info.note}</p>}
        <dl>
          <dt>{info.tables.length > 1 ? "Tables" : "Table"}</dt><dd>{info.tables.map((t) => <code key={t}>{t}</code>)}</dd>
          <dt>{when ? "As of" : "Read"}</dt><dd>{when ?? info.read}</dd>
        </dl>
        <p className="s-links"><a href="/data">Data and methods</a><a href="/data/licenses">Licenses</a></p>
      </div>
    </>
  );
}
