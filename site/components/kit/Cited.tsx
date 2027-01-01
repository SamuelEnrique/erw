"use client";
// Session 49501 (chain 1016): the citation card. A small mark beside a figure, a chart or a table; a click, a tap, Enter or Space opens a
// card with the source, the table, when it was read, and the way to the method, the file and the license. One component for every page.
// The card is the browser's own popover: it works before the page's script has loaded, Escape and a click outside close it, one is open at
// a time and it stands over everything. This file adds its place beside the mark and moves the keyboard into it. On a phone it stands at
// the foot of the screen (kit.css). A grid whose license we lack is named on the page beside the mark, whether the card is open or not.
import { useId, useRef, type ToggleEvent } from "react";
import { useInternal } from "@/components/Internal";
import { SiteLink } from "@/components/SiteLink";
import { siteOpen } from "@/lib/openpages";
import type { Citation } from "@/lib/citation";
import "./kit.css";

/** A notice that stays on the page: a grid whose prices we have no license to show. */
export function Held({ grids }: { grids: string[] }) {
  return grids.length === 0 ? null : <span className="k-held" data-held-notice={grids.join(" ")}>license needed: {grids.join(", ")}</span>;
}

export function Cited({ c }: { c: Citation }) {
  const id = `cite${useId()}`, mark = useRef<HTMLButtonElement>(null), card = useRef<HTMLSpanElement>(null);
  const internal = useInternal(), files = internal || siteOpen();   // as app/data/DownloadCell.tsx: the download answers nobody else yet
  /** Under the mark, or over it where there is no room, and never past the window's edge. A phone's place is the style sheet's. */
  const place = (e: ToggleEvent<HTMLSpanElement>) => {
    const m = mark.current, k = card.current;
    if (!m || !k || e.newState !== "open") return;
    if (!matchMedia("(max-width: 640px)").matches) {
      const b = m.getBoundingClientRect(), w = k.offsetWidth, h = k.offsetHeight, wide = document.documentElement.clientWidth, up = b.bottom + 8 + h > innerHeight && b.top - 8 - h > 0;
      k.style.left = `${Math.max(12, Math.min(wide - w - 12, b.left - 16)) + scrollX}px`;
      k.style.top = `${(up ? b.top - 8 - h : Math.max(12, Math.min(b.bottom + 8, innerHeight - h - 12))) + scrollY}px`;   // no room either way: as low as the window lets it
    } else { k.style.left = ""; k.style.top = ""; }
    k.focus({ preventScroll: true });
  };
  return (
    <span className="k-cite" data-cite={c.tables.map((t) => t.name).join(" ")}>
      <button type="button" ref={mark} className="k-mark" popoverTarget={id} aria-haspopup="dialog" aria-label={`Source: ${c.what}`}>
        <svg viewBox="0 0 12 14" width="12" height="14" aria-hidden="true"><ellipse cx="6" cy="3" rx="4.75" ry="2" /><path d="M1.250 3v8c0 1.100 2.100 2 4.750 2s4.750-.9 4.750-2V3M1.250 7c0 1.100 2.100 2 4.750 2s4.750-.9 4.750-2" /></svg>
      </button>
      <Held grids={c.held} />
      <span popover="auto" id={id} ref={card} className="k-card" role="dialog" aria-label={`Source: ${c.what}`} tabIndex={-1} onToggle={place}>
        <span className="k-what">{c.what}</span>
        {c.tables.map((t) => (
          <span key={t.name} className="k-table">
            <span className="k-from">{t.source}</span>
            <span className="k-row"><b>Table</b>{t.csv === "no" ? <span className="k-name">{t.name}</span> : <SiteLink href={`/data#${t.name}`} gate="plain" className="k-name">{t.name}</SiteLink>}</span>
            <span className="k-row"><b>License</b><SiteLink href="/data/licenses" gate="plain">{t.license}</SiteLink></span>
            <span className="k-row"><b>CSV</b>{t.csv === "held" ? <span>not offered: license needed</span> : t.csv === "no" ? <span>not on this site yet</span> : files ? <a href={`/api/download?table=${t.name}`}>Download</a> : <span>on this site</span>}</span>
          </span>
        ))}
        <span className="k-row k-read"><b>Read</b><time dateTime={c.read}>{c.readWords}</time></span>
        {c.note && <span className="k-note">{c.note}</span>}
        <span className="k-ways"><SiteLink href={`/data/methods/${c.method}${c.part ? `#${c.part}` : ""}`} gate="plain">Method</SiteLink><button type="button" popoverTarget={id} popoverTargetAction="hide">Close</button></span>
      </span>
    </span>
  );
}
