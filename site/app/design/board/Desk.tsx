"use client";
// Chain 1001 (session 43700): what the price board does. Any price on the page is a button: it opens that price's whole history, with its date and source, at the foot of the
// window. The finder looks through all of them. The page's figures are drawn by the server; the file of rows is asked for when the first price is opened or looked for.
import { useCallback, useEffect, useMemo, useRef, useState, type ReactNode } from "react";
import { Plot, type Line } from "./Plot";
import { dayOf, move, old, say, scale, unitOf, unitWords, when, type Open } from "./words";

type File = { built: string; sources: string[]; bases: string[]; rows: Record<string, Open> };
let once: Promise<File> | null = null;
const file = () => (once ??= import("@/data/design1001/board_open.json").then((m) => m.default as unknown as File));
const RANGE: [string, number, string][] = [["3 months", 92, "D"], ["1 year", 366, "DW"], ["5 years", 1828, "DWMQ"], ["All", 1e6, "DWMQ"]];
const plain = (s: string) => s.replace(/ \([a-z0-9_, ]+\)$/, "");
const spot = (r: Open) => r.a.replace(/,? ?(monthly|weekly|quarterly)$/, "");

export function Desk({ children }: { children: ReactNode }) {
  const [id, setId] = useState<string | null>(null), [all, setAll] = useState<File | null>(null), [hist, setHist] = useState<{ id: string; pts: [number, number][] } | null>(null), [bad, setBad] = useState(false), [range, setRange] = useState<number | null>(null), [on, setOn] = useState<string | undefined>();
  const from = useRef<HTMLElement | null>(null), panel = useRef<HTMLElement>(null);
  const open = useCallback((x: string | null, day?: string) => { setId(x); setOn(day); setRange(null); setBad(false); const u = new URL(window.location.href); if (x) u.searchParams.set("price", x); else u.searchParams.delete("price"); window.history.replaceState(window.history.state, "", u); }, []);
  const shut = useCallback(() => { open(null); from.current?.focus({ preventScroll: true }); }, [open]);
  useEffect(() => { const q = new URLSearchParams(window.location.search).get("price"); if (q) { const t = setTimeout(() => setId(q), 0); return () => clearTimeout(t); } }, []);
  useEffect(() => { if (!id) return; const esc = (e: KeyboardEvent) => { if (e.key === "Escape") shut(); }; window.addEventListener("keydown", esc); return () => window.removeEventListener("keydown", esc); }, [id, shut]);
  useEffect(() => {
    if (!id) return;
    let off = false;
    Promise.all([file(), fetch(`/board/s/${encodeURIComponent(id)}.json`).then((r) => { if (!r.ok) throw new Error(String(r.status)); return r.json() as Promise<{ t0: string; d: number[]; v: number[] }>; })])
      .then(([f, h]) => { if (off) return; const r = f.rows[id]; if (!r) throw new Error("no such price"); const z = dayOf(h.t0), pts = h.d.map((d, i) => [z + d, h.v[i]] as [number, number]); for (const [t, v] of r.nw ?? []) pts.push([dayOf(t), v]); setAll(f); setHist({ id, pts }); })
      .catch(() => { if (!off) setBad(true); });
    return () => { off = true; };
  }, [id]);
  const r = id && all ? all.rows[id] : null, u = r ? unitOf(r) : "", ready = r && hist && hist.id === id ? hist.pts : null;
  const span = ready ? ready[ready.length - 1][0] - ready[0][0] : 0, ranges = r ? RANGE.filter(([, d, f], i) => f.includes(r.f) && (i === RANGE.length - 1 || span > d * 1.1)) : [], days = range ?? (r && ready ? ({ D: 366, W: 1828, M: 1828, Q: 1e6 } as Record<string, number>)[r.f] : 0);
  const lines = useMemo<Line[] | null>(() => { if (!ready || !r) return null; const end = ready[ready.length - 1][0], q = ready.filter(([d]) => d >= end - days); return [{ name: r.l, fill: "#2E2D29", u, pts: q.length > 1 ? q : ready }]; }, [ready, r, u, days]);
  const save = () => { if (!ready || !r) return; const rows = ready.map(([d, v]) => `${new Date(d * 86_400_000).toISOString().slice(0, 10)},${v}`), b = new Blob([`# ${r.l}, ${r.a}. ${r.u}. ${all!.sources[r.s]}\ndate,value\n${rows.join("\n")}\n`], { type: "text/csv" }), a = document.createElement("a"); a.href = URL.createObjectURL(b); a.download = `${id}.csv`; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 2000); };
  return (
    <div className="q-desk" onClick={(e) => { const b = (e.target as HTMLElement).closest<HTMLElement>("[data-price]"); if (b) { if (!b.closest(".q-found")) from.current = b; open(b.dataset.price!, b.dataset.on);
      // pass 9: on a phone the history covers the lower half of the window, so the price pressed is brought up under the page's own bar, where it stays in sight
      if (window.innerWidth < 700 && !b.closest(".q-found, .q-panel")) { const y = b.getBoundingClientRect().top; if (y > 190) window.scrollBy({ top: y - 150, behavior: "instant" }); } } }}>
      {id && <style>{`[data-price="${id.replace(/[^\w-]/g, "")}"]{background:var(--cardinal)!important;color:#fff!important}`}</style>}
      {children}
      {id && <aside className="q-panel" ref={panel} aria-label="A price and its history" aria-live="polite">
        <div className="f-wrap">
          <button type="button" className="q-shut" onClick={shut}>Close</button>
          {bad ? <p className="q-wait">That price&rsquo;s history did not load. <button type="button" onClick={() => { const x = id; setId(null); setBad(false); setTimeout(() => setId(x), 0); }}>Try again</button></p> : !r || !lines ? <p className="q-wait">Loading its history</p> : <>
            <div className="q-what">
              <h2>{r.l}</h2><p className="q-where">{spot(r)}</p>
              <p className="q-now"><b>{say(r.v, u)}</b><span>{unitWords(u)}<time className={old(r, all!.built) ? "is-old" : undefined}>{when(r.t, r.f, all!.built)}{old(r, all!.built) && ": no newer figure is held"}</time></span></p>
              <dl>{([["Week", r.w], ["Month", r.m], ["Year", r.y]] as const).filter(([, m]) => m).map(([k, m]) => <div key={k}><dt>{k}</dt><dd className={m![1] < 0 ? "is-down" : undefined}>{move(m, u) || `${m![1] < 0 ? "\u2212" : "+"}${say(Math.abs(m![1]), u)}`}</dd></div>)}</dl>
            </div>
            <div className="q-hist">
              <div className="q-tools">{ranges.length > 1 && <ul>{ranges.map(([w, d]) => <li key={w}><button type="button" aria-pressed={d === days || (d === 1e6 && !ranges.some((x) => x[1] === days))} onClick={() => setRange(d)}>{w}</button></li>)}</ul>}<button type="button" onClick={save}>Save as CSV</button></div>
              <Plot key={`${id}${days}`} lines={lines} f={r.f} rest={on && on !== r.t ? dayOf(on) : undefined} label={`${r.l}, ${spot(r)}: use the arrow keys to read a day`} />
            </div>
            <p className="q-src"><b>Source</b> {plain(all!.sources[r.s])}.{r.fx && <> <b>How it is made</b> {r.fx.replace(/\.$/, "")}.</>} {all!.bases[r.b]}{scale(u) !== 1 && u === "cents" ? " Written here in cents a kilowatt-hour." : ""}</p>
          </>}
        </div>
      </aside>}
    </div>
  );
}

/** The finder: words of a price's name, place or code, over every price of the board. */
export function Find({ count }: { count: number }) {
  const [q, setQ] = useState(""), [all, setAll] = useState<File | null>(null), [on, setOn] = useState(false), box = useRef<HTMLDivElement>(null);
  const list = useMemo(() => (all ? Object.entries(all.rows).map(([id, r]) => ({ id, r, hay: `${r.l} ${r.a} ${id}`.toLowerCase() })) : []), [all]);
  const want = q.toLowerCase().split(/\s+/).filter(Boolean), found = want.length ? list.filter((x) => want.every((w) => x.hay.includes(w))) : [];
  useEffect(() => { const away = (e: Event) => { if (!box.current?.contains(e.target as Node)) setOn(false); }; document.addEventListener("pointerdown", away); return () => document.removeEventListener("pointerdown", away); }, []);
  const step = (e: React.KeyboardEvent, by: number) => { const b = [...(box.current?.querySelectorAll<HTMLElement>("input, .q-found button") ?? [])], i = b.indexOf(document.activeElement as HTMLElement); e.preventDefault(); b[Math.max(0, Math.min(b.length - 1, i + by))]?.focus(); };
  return (
    <div className="q-find" ref={box} role="search" onKeyDown={(e) => { if (e.key === "ArrowDown") step(e, 1); else if (e.key === "ArrowUp") step(e, -1); else if (e.key === "Escape") setOn(false); }}>
      <input type="text" enterKeyHint="search" value={q} aria-label={`Find one of ${count.toLocaleString("en-US")} prices`} placeholder="Find a price: electricity Ohio" onFocus={() => { setOn(true); void file().then(setAll); }} onChange={(e) => { setQ(e.target.value); setOn(true); }} />{q && <button type="button" className="q-wipe" aria-label="Clear" onClick={() => { setQ(""); box.current?.querySelector("input")?.focus(); }}><svg viewBox="0 0 12 12" width="12" height="12" aria-hidden="true"><path d="M2 2l8 8M10 2l-8 8" /></svg></button>}
      {on && want.length > 0 && all && <div className="q-found"><p>{found.length === 0 ? "No price by that name" : found.length === 1 ? "One price" : `${found.length.toLocaleString("en-US")} prices${found.length > 40 ? ", the first 40" : ""}`}</p>
        <ul>{found.slice(0, 40).map(({ id, r }) => <li key={id}><button type="button" data-price={id} onClick={() => setOn(false)}><span>{r.l}<small>{spot(r)}</small></span><b>{say(r.v, unitOf(r))}<small>{unitWords(unitOf(r))}</small></b><small className={old(r, all.built) ? "is-old" : undefined}>{when(r.t, r.f, all.built, true)}{old(r, all.built) && <i>old</i>}</small></button></li>)}</ul></div>}
    </div>
  );
}
