"use client";
// Energy Research Warehouse (ERW) site, chain 1002 (session 44000): the pages of a composed report and its marks. The behaviour is chain
// 985's shell (../reportview/Shell.tsx): everything is an address in the page (#trends a page, #S18 a line in Sources,
// #section-5 a section of the full text), so the browser's Back returns a reader from a source to the sentence they left; a
// mark under the pointer or the keyboard shows the line it stands for. No download, no copy, no print control.
import { useCallback, useEffect, useRef, useState, useSyncExternalStore, type FocusEvent, type KeyboardEvent, type MouseEvent, type CSSProperties, type PointerEvent, type ReactNode } from "react";

export type PaperPage = { key: string; label: string; body: ReactNode; /** the claim of the page, printed beside the link that leads to it */ head?: string };
const listen = (f: () => void) => { addEventListener("hashchange", f); return () => removeEventListener("hashchange", f); };
const hashNow = () => decodeURIComponent(location.hash.slice(1));
const SOURCE = /^[STR]\d+$/;

export function PaperShell({ pages, lines, dagger }: { pages: PaperPage[]; lines: Record<string, string>; dagger: string }) {
  const hash = useSyncExternalStore(listen, hashNow, () => "");
  const pageOf = useCallback((h: string) => (SOURCE.test(h) ? "sources" : /^section-\d+$/.test(h) ? "full" : /^co-/.test(h) ? "startups" : pages.find((p) => p.key === h)?.key ?? pages[0].key), [pages]);
  const page = pageOf(hash), source = SOURCE.test(hash) ? hash : null;
  const bar = useRef<HTMLDivElement>(null), root = useRef<HTMLDivElement>(null), left = useRef(new Map<string, number>()), asked = useRef(false);
  const [from, setFrom] = useState<string | null>(null);
  const [card, setCard] = useState<{ id: string; x: number; y: number; up: boolean; room: number; pin?: boolean } | null>(null);
  const [menu, setMenu] = useState(false), closing = useRef<ReturnType<typeof setTimeout> | null>(null), opener = useRef<HTMLElement | null>(null), inPanel = useRef(false), title = useRef("");

  useEffect(() => {
    root.current?.querySelector("[data-lit]")?.removeAttribute("data-lit");
    title.current ||= document.title;
    document.title = `${pages.find((p) => p.key === page)!.label}: ${title.current}`;
    if (!hash) return;
    const was = left.current.get(hash), byLink = asked.current; asked.current = false;
    const el = document.getElementById(hash);
    if (source && el) el.setAttribute("data-lit", "1");
    if (!byLink && was !== undefined) { scrollTo({ top: was }); return; }
    if (source && el) { el.scrollIntoView({ block: "start" }); el.focus({ preventScroll: true }); return; }
    if (el && /^(section|co)-/.test(hash)) { el.scrollIntoView({ block: "start" }); return; }
    const top = root.current?.getBoundingClientRect().top ?? 0;
    if (top < 0) scrollTo({ top: scrollY + top });
    if (inPanel.current) document.querySelector<HTMLElement>(`#panel-${page} h1`)?.focus({ preventScroll: true });
    inPanel.current = false;
  }, [hash, source, page, pages]);

  const click = (e: MouseEvent) => {
    const more = (e.target as Element).closest<HTMLElement>('button[data-src], span[data-src="a"]');
    if (more) { show(more, true); opener.current = more; if (e.detail === 0) requestAnimationFrame(() => root.current?.querySelector<HTMLElement>(".card-src a")?.focus()); return; }
    const a = (e.target as Element).closest<HTMLAnchorElement>('a[href^="#"]');
    if (!a || e.ctrlKey || e.metaKey || e.shiftKey) return;
    left.current.set(hash || pages[0].key, scrollY);
    if (!hash) history.replaceState(history.state, "", `#${pages[0].key}`);
    asked.current = true; inPanel.current = menu || !a.closest('[role="tablist"]'); setCard(null); setMenu(false);
    if (a.dataset.src || a.dataset.line) setFrom(pages.find((p) => p.key === page)?.label ?? null);
  };
  const show = (m: HTMLElement, pin = false) => {
    if (closing.current) clearTimeout(closing.current);
    root.current?.querySelectorAll('[aria-describedby="source-card"]').forEach((q) => q.removeAttribute("aria-describedby"));
    const r = m.getBoundingClientRect(), up = r.bottom + 60 + 44 * m.dataset.src!.split(" ").length > innerHeight && r.top > innerHeight - r.bottom;
    m.setAttribute("aria-describedby", "source-card");
    setCard({ id: m.dataset.src!, x: Math.max(12, Math.min(r.left - 12, document.documentElement.clientWidth - 372)), y: up ? innerHeight - r.top + 6 : r.bottom + 6, up, room: Math.max(120, (up ? r.top : innerHeight - r.bottom) - 18), pin });
  };
  const drop = () => { root.current?.querySelectorAll('[aria-describedby="source-card"]').forEach((m) => m.removeAttribute("aria-describedby")); setCard(null); };
  const near = (t: EventTarget) => {
    const m = (t as Element).closest?.<HTMLElement>("[data-src]");
    if ((t as Element).closest?.(".card-src")) { if (closing.current) clearTimeout(closing.current); return; }
    if (m) { if (!(card?.pin && card.id === m.dataset.src)) show(m); return; }
    if (card && !card.pin) { if (closing.current) clearTimeout(closing.current); closing.current = setTimeout(drop, 180); }
  };
  const keys = (e: KeyboardEvent) => {
    const i = pages.findIndex((p) => p.key === page), next = (i + 1) % pages.length, back = (i + pages.length - 1) % pages.length;
    if (menu) {       // the narrow screen's list: the arrows walk it, Enter opens a page
      const all = [...(bar.current?.querySelectorAll<HTMLElement>('[role="tab"]') ?? [])], at = all.indexOf(document.activeElement as HTMLElement), go = { ArrowDown: at + 1, ArrowUp: at - 1, Home: 0, End: all.length - 1 }[e.key];
      if (go !== undefined) { e.preventDefault(); all[(go + all.length) % all.length]?.focus(); }
      return;
    }
    const to = { ArrowRight: next, ArrowLeft: back, Home: 0, End: pages.length - 1 }[e.key];
    if (to === undefined) return;
    e.preventDefault(); left.current.set(hash, scrollY); asked.current = true; location.hash = pages[to].key;
    bar.current?.querySelectorAll<HTMLElement>('[role="tab"]')[to]?.focus({ preventScroll: true });
  };
  useEffect(() => {
    let focused = 0;
    const off = () => { if (performance.now() - focused > 250) setCard(null); }, seen = () => { focused = performance.now(); }, esc = (e: globalThis.KeyboardEvent) => { if (e.key === "Escape") { if ((document.activeElement as Element | null)?.closest?.(".card-src")) opener.current?.focus(); setCard(null); if (bar.current?.parentElement?.dataset.open && bar.current.contains(document.activeElement)) bar.current.parentElement.querySelector<HTMLElement>(".pages-open")?.focus(); setMenu(false); } };
    const out = (e: globalThis.PointerEvent) => { if (!(e.target as Element).closest?.(".card-src, [data-src]")) setCard(null); };
    addEventListener("focusin", seen); addEventListener("scroll", off, { passive: true }); addEventListener("keydown", esc); addEventListener("pointerdown", out);
    return () => { removeEventListener("focusin", seen); removeEventListener("scroll", off); removeEventListener("keydown", esc); removeEventListener("pointerdown", out); };
  }, []);
  // more than twelve pages do not fit one line: two ruled rows of equal columns (aip.css)
  const many = pages.length > 12, half = Math.ceil(pages.length / 2);
  return (
    <div ref={root} onClick={click} onPointerOver={(e: PointerEvent) => { if (e.pointerType !== "touch") near(e.target); }} onPointerLeave={() => { if (!card?.pin) setCard(null); }}
      onFocus={(e: FocusEvent) => { if ((e.target as Element).matches(":focus-visible")) near(e.target); }} onBlur={(e) => { if (!(e.relatedTarget as Element | null)?.closest?.(".card-src")) setCard(null); }} data-report-tab={page}>
      <div className="pages" data-open={menu ? 1 : undefined} data-many={many ? 1 : undefined} style={many ? ({ "--half": half } as CSSProperties) : undefined}>
        <button type="button" className="pages-open" aria-expanded={menu} onClick={() => setMenu(!menu)}><span>{pages.find((p) => p.key === page)!.label}</span><span>{menu ? "Close" : `All ${pages.length} pages`}</span></button>
        <div ref={bar} role="tablist" aria-label="The pages of the report" onKeyDown={keys} className="pages-in">
          {pages.map((p, i) => <a key={p.key} href={`#${p.key}`} id={`tab-${p.key}`} role="tab" data-low={many && i >= half ? 1 : undefined} aria-selected={p.key === page} aria-controls={`panel-${p.key}`} tabIndex={menu || p.key === page ? 0 : -1} data-label={p.label}>{p.label}</a>)}
        </div>
      </div>
      {pages.map((p, i) => (
        <div key={p.key} id={`panel-${p.key}`} role="tabpanel" aria-labelledby={`tab-${p.key}`} hidden={p.key !== page}>
          {p.body}
          <div className="turn">
            <p className="note">{i ? "" : dagger}</p>
            {pages[i + 1] ? <a className="next" href={`#${pages[i + 1].key}`}>Next: {pages[i + 1].label}{pages[i + 1].head ? <span className="next-says">{pages[i + 1].head}</span> : null}</a> : <a className="next" href={`#${pages[0].key}`}>Back to {pages[0].label.toLowerCase()}</a>}
          </div>
        </div>
      ))}
      {page === "sources" && source && from ? <button type="button" onClick={() => history.back()} className="goback">Back to {from.toLowerCase()}</button> : null}
      {card ? <div role={card.pin ? "dialog" : "tooltip"} aria-label={card.pin ? "The sources of this claim" : undefined} id="source-card" className="card-src" style={{ left: card.x, maxHeight: `min(46vh, ${Math.round(card.room)}px)`, ...(card.up ? { bottom: card.y } : { top: card.y }) }} data-source-card={card.id}
        onKeyDown={(e) => { if (e.key !== "Tab") return; const all = [...e.currentTarget.querySelectorAll("a")], end = e.shiftKey ? all[0] : all[all.length - 1]; if (document.activeElement === end && opener.current) { opener.current.focus(); setCard(null); if (e.shiftKey) e.preventDefault(); } }}>
        {card.id === "a" ? <p>Our own sum, from the figures cited beside it.</p> : card.id.split(" ").map((id) => <p key={id}><a href={`#${id}`} data-line={id}><span className="fig">{id.replace(/^S/, "")}</span>{lines[id]}</a></p>)}
      </div> : null}
    </div>
  );
}
