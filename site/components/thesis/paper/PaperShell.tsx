"use client";
// Energy Research Warehouse (ERW) site, chain 1002 (session 44000): the pages of a composed report and its marks. The behaviour is chain
// 985's shell (../reportview/Shell.tsx): everything is an address in the page (#trends a page, #S18 a line in Sources,
// #section-5 a section of the full text), so the browser's Back returns a reader from a source to the sentence they left; a
// mark under the pointer or the keyboard shows the line it stands for. No download, no copy, no print control.
import { useCallback, useEffect, useRef, useState, useSyncExternalStore, type FocusEvent, type KeyboardEvent, type MouseEvent, type PointerEvent, type ReactNode } from "react";

export type PaperPage = { key: string; label: string; body: ReactNode };
const listen = (f: () => void) => { addEventListener("hashchange", f); return () => removeEventListener("hashchange", f); };
const hashNow = () => decodeURIComponent(location.hash.slice(1));
const SOURCE = /^[ST]\d+$/;

export function PaperShell({ pages, lines, dagger }: { pages: PaperPage[]; lines: Record<string, string>; dagger: string }) {
  const hash = useSyncExternalStore(listen, hashNow, () => "");
  const pageOf = useCallback((h: string) => (SOURCE.test(h) ? "sources" : /^section-\d+$/.test(h) ? "full" : pages.find((p) => p.key === h)?.key ?? pages[0].key), [pages]);
  const page = pageOf(hash), source = SOURCE.test(hash) ? hash : null;
  const bar = useRef<HTMLDivElement>(null), root = useRef<HTMLDivElement>(null), left = useRef(new Map<string, number>()), asked = useRef(false);
  const [from, setFrom] = useState<string | null>(null);
  const [card, setCard] = useState<{ id: string; x: number; y: number; up: boolean } | null>(null);

  useEffect(() => {
    root.current?.querySelector("[data-lit]")?.removeAttribute("data-lit");
    const on = bar.current?.querySelector<HTMLElement>('[aria-selected="true"]');
    if (on && bar.current) bar.current.scrollLeft = on.offsetLeft - 24;
    if (!hash) return;
    const was = left.current.get(hash), byLink = asked.current; asked.current = false;
    const el = document.getElementById(hash);
    if (source && el) el.setAttribute("data-lit", "1");
    if (!byLink && was !== undefined) { scrollTo({ top: was }); return; }
    if (source && el) { el.scrollIntoView({ block: "start" }); el.focus({ preventScroll: true }); return; }
    if (el && hash.startsWith("section-")) { el.scrollIntoView({ block: "start" }); return; }
    const top = root.current?.getBoundingClientRect().top ?? 0;
    if (top < 0) scrollTo({ top: scrollY + top });
  }, [hash, source]);

  const click = (e: MouseEvent) => {
    const a = (e.target as Element).closest<HTMLAnchorElement>('a[href^="#"]');
    if (!a || e.ctrlKey || e.metaKey || e.shiftKey) return;
    left.current.set(hash || pages[0].key, scrollY);
    if (!hash) history.replaceState(history.state, "", `#${pages[0].key}`);
    asked.current = true; setCard(null);
    if (a.dataset.src) setFrom(pages.find((p) => p.key === page)?.label ?? null);
  };
  const near = (t: EventTarget) => {
    const m = (t as Element).closest?.<HTMLElement>("[data-src]");
    if (!m) { setCard(null); return; }
    const r = m.getBoundingClientRect(), up = r.bottom + 130 > innerHeight;
    setCard({ id: m.dataset.src!, x: Math.max(12, Math.min(r.left - 12, document.documentElement.clientWidth - 352)), y: up ? innerHeight - r.top + 6 : r.bottom + 6, up });
  };
  const keys = (e: KeyboardEvent) => {
    const i = pages.findIndex((p) => p.key === page), to = { ArrowRight: (i + 1) % pages.length, ArrowLeft: (i + pages.length - 1) % pages.length, Home: 0, End: pages.length - 1 }[e.key];
    if (to === undefined) return;
    e.preventDefault(); left.current.set(hash, scrollY); asked.current = true; location.hash = pages[to].key;
    bar.current?.querySelectorAll<HTMLElement>('[role="tab"]')[to]?.focus({ preventScroll: true });
  };
  useEffect(() => { const off = () => setCard(null); addEventListener("scroll", off, { passive: true }); return () => removeEventListener("scroll", off); }, []);
  return (
    <div ref={root} onClick={click} onPointerOver={(e: PointerEvent) => { if (e.pointerType !== "touch") near(e.target); }} onPointerLeave={() => setCard(null)}
      onFocus={(e: FocusEvent) => { if ((e.target as Element).matches(":focus-visible")) near(e.target); }} onBlur={() => setCard(null)} data-report-tab={page}>
      <div className="pages">
        <div ref={bar} role="tablist" aria-label="The pages of the report" onKeyDown={keys} className="pages-in">
          {pages.map((p) => <a key={p.key} href={`#${p.key}`} id={`tab-${p.key}`} role="tab" aria-selected={p.key === page} aria-controls={`panel-${p.key}`} tabIndex={p.key === page ? 0 : -1}>{p.label}</a>)}
        </div>
      </div>
      {pages.map((p, i) => (
        <div key={p.key} id={`panel-${p.key}`} role="tabpanel" aria-labelledby={`tab-${p.key}`} hidden={p.key !== page}>
          {p.body}
          <div className="turn" style={{ marginTop: 56 }}>
            <p className="note" style={{ maxWidth: "62ch" }}>{p.key === "sources" ? "" : dagger}</p>
            {pages[i + 1] ? <a className="next" href={`#${pages[i + 1].key}`}>Next: {pages[i + 1].label}</a> : <a className="next" href={`#${pages[0].key}`}>Back to {pages[0].label.toLowerCase()}</a>}
          </div>
        </div>
      ))}
      {page === "sources" && source && from ? <button type="button" onClick={() => history.back()} className="goback">Back to {from.toLowerCase()}</button> : null}
      {card ? <div role="tooltip" className="card-src" style={{ left: card.x, ...(card.up ? { bottom: card.y } : { top: card.y }) }} data-source-card={card.id}>
        {card.id === "a" ? dagger : <><span className="fig" style={{ color: "var(--cardinal)", marginRight: 8 }}>{card.id}</span>{lines[card.id]}</>}
      </div> : null}
    </div>
  );
}
