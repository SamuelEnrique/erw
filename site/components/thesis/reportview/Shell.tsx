"use client";
// Energy Research Warehouse (ERW) site, chain 985 (session 33065): the tabs of a finished report and its marks. Everything is an address
// in the page: #market is a tab, #S18 a line in Sources, #section-5 a section, so the browser's own Back returns a reader
// from a source to the sentence they left. The panels are drawn on the server; this shows one of them, and beside a mark
// under the pointer or the keyboard the line it stands for. No download, no copy, no print control: a report is read here.
import { useCallback, useEffect, useRef, useState, useSyncExternalStore, type FocusEvent, type KeyboardEvent, type MouseEvent, type PointerEvent, type ReactNode } from "react";

export type Panel = { key: string; label: string; sections: number[]; body: ReactNode };
const listen = (f: () => void) => { addEventListener("hashchange", f); return () => removeEventListener("hashchange", f); };
const hashNow = () => decodeURIComponent(location.hash.slice(1));

export function Shell({ panels, lines, arithmetic }: { panels: Panel[]; lines: Record<string, string>; arithmetic: string }) {
  const hash = useSyncExternalStore(listen, hashNow, () => "");
  const tabOf = useCallback((h: string) => {
    if (/^[ST]\d+$/.test(h)) return "sources";
    const n = Number(/^section-(\d+)$/.exec(h)?.[1]);
    return panels.find((p) => p.key === h || p.sections.includes(n))?.key ?? panels[0].key;
  }, [panels]);
  const tab = tabOf(hash), source = /^[ST]\d+$/.test(hash) ? hash : null;
  const bar = useRef<HTMLDivElement>(null), root = useRef<HTMLDivElement>(null), left = useRef(new Map<string, number>()), asked = useRef(false);
  const [from, setFrom] = useState<string | null>(null);
  const [card, setCard] = useState<{ id: string; x: number; y: number; up: boolean } | null>(null);

  // where the reader lands: the line asked for in the middle, a section's title or a tab's top under the bar, and after Back the place they left
  useEffect(() => {
    root.current?.querySelector("[data-lit]")?.removeAttribute("data-lit");
    const on = bar.current?.querySelector<HTMLElement>('[aria-selected="true"]');
    if (on && bar.current) bar.current.scrollLeft = on.offsetLeft - 24;
    if (!hash) return;
    const was = left.current.get(hash), byLink = asked.current; asked.current = false;
    const el = document.getElementById(hash);
    if (source && el) el.setAttribute("data-lit", "1");
    if (!byLink && was !== undefined) { scrollTo({ top: was }); return; }
    if (source && el) { el.scrollIntoView({ block: "start" }); el.focus({ preventScroll: true }); return; }   // its own margin holds it a third of the way down
    if (el && hash.startsWith("section-")) { el.scrollIntoView({ block: "start" }); return; }
    const top = root.current?.getBoundingClientRect().top ?? 0;
    if (top < 0) scrollTo({ top: scrollY + top });
  }, [hash, source]);

  const click = (e: MouseEvent) => {
    const a = (e.target as Element).closest<HTMLAnchorElement>('a[href^="#"]');
    if (!a || e.ctrlKey || e.metaKey || e.shiftKey) return;
    left.current.set(hash || panels[0].key, scrollY);
    if (!hash) history.replaceState(history.state, "", `#${panels[0].key}`);     // so that Back from the first jump has a place to return to
    asked.current = true; setCard(null);
    if (a.dataset.src) setFrom(panels.find((p) => p.key === tab)?.label ?? null);
  };
  const near = (t: EventTarget) => {
    const m = (t as Element).closest?.<HTMLElement>("[data-src]");
    if (!m) { setCard(null); return; }
    const r = m.getBoundingClientRect(), up = r.bottom + 130 > innerHeight;
    setCard({ id: m.dataset.src!, x: Math.max(12, Math.min(r.left - 12, document.documentElement.clientWidth - 352)), y: up ? innerHeight - r.top + 6 : r.bottom + 6, up });
  };
  const keys = (e: KeyboardEvent) => {
    const i = panels.findIndex((p) => p.key === tab), to = { ArrowRight: (i + 1) % panels.length, ArrowLeft: (i + panels.length - 1) % panels.length, Home: 0, End: panels.length - 1 }[e.key];
    if (to === undefined) return;
    e.preventDefault(); left.current.set(hash, scrollY); asked.current = true; location.hash = panels[to].key;
    bar.current?.querySelectorAll<HTMLElement>('[role="tab"]')[to]?.focus({ preventScroll: true });
  };
  useEffect(() => { const off = () => setCard(null); addEventListener("scroll", off, { passive: true }); return () => removeEventListener("scroll", off); }, []);
  return (
    <div ref={root} onClick={click} onPointerOver={(e: PointerEvent) => { if (e.pointerType !== "touch") near(e.target); }} onPointerLeave={() => setCard(null)}
      onFocus={(e: FocusEvent) => { if ((e.target as Element).matches(":focus-visible")) near(e.target); }} onBlur={() => setCard(null)} data-report-tab={tab}>
      <div className="sticky top-0 z-20 -mx-4 bg-white px-4">
        <div ref={bar} role="tablist" aria-label="The report" onKeyDown={keys} className="relative flex gap-x-6 overflow-x-auto overflow-y-hidden border-b border-rule [scrollbar-width:none] lg:gap-x-8" style={{ background: "#FFFFFF" }}>
          {panels.map((p) => <a key={p.key} href={`#${p.key}`} id={`tab-${p.key}`} role="tab" aria-selected={p.key === tab} aria-controls={`panel-${p.key}`} tabIndex={p.key === tab ? 0 : -1}
            className={`inline-flex min-h-[48px] shrink-0 items-center whitespace-nowrap border-b-2 text-sm no-underline! ${p.key === tab ? "border-accent font-medium text-ink!" : "border-transparent text-muted! hover:text-ink!"}`}>{p.label}</a>)}
        </div>
      </div>
      {panels.map((p) => (
        <div key={p.key} id={`panel-${p.key}`} role="tabpanel" aria-labelledby={`tab-${p.key}`} hidden={p.key !== tab} className="pt-8">
          {p.key === "sources" && source && from ? <button type="button" onClick={() => history.back()} className="fixed bottom-5 left-1/2 z-20 min-h-[44px] -translate-x-1/2 border bg-white px-5 text-sm shadow-sm">Back to {from}</button> : null}
          {p.body}
        </div>
      ))}
      {card ? (
        <div role="tooltip" className="pointer-events-none fixed z-30 w-[340px] max-w-[calc(100vw-24px)] border border-rule bg-white px-3 py-2 text-xs leading-normal shadow-sm" style={{ left: card.x, ...(card.up ? { bottom: card.y } : { top: card.y }) }} data-source-card={card.id}>
          <span className="mr-2 font-mono text-accent">{card.id}</span>{card.id === "a" ? arithmetic : lines[card.id]}
        </div>
      ) : null}
    </div>
  );
}
