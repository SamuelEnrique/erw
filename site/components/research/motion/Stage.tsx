"use client";
// Energy Research Warehouse (ERW) site, session 12600 (chain 810): a finding in the motion layout, drawn in the page.
// The frame of the posts (motion/src/Post.tsx, approved 17 November 2026; the format's rules of 25 November): the
// header "ERW Research" (ERW in cardinal, Research in ink) and a plain title, both there from the first instant; the
// chart, which takes most of the frame and moves at an even pace for ten seconds; then the source line. No character.
// It is not a video: the chart animates in the browser from the finding's own figures, so a day's finding never waits
// on a render. A replay control; with reduced motion set, the last frame is shown still. Once the chart has finished,
// the pointer (or a finger) on a mark gives its figure; the same figures are a table under the frame.
import { useCallback, useEffect, useId, useRef, useState, type PointerEvent as ReactPointerEvent } from "react";
import "./motion.css";
import type { Chart, Finding } from "./types";
import { AreaChart, BarsChart, ColumnsChart, LineChart, MultiplesChart, RibbonChart, SlopeChart, StairsChart } from "./charts-a";
import { BlocksChart, DivergingChart, DotsChart, Grid100Chart, HeatChart, StackChart } from "./charts-b";

/** How long the chart moves, in milliseconds: about ten seconds, at an even pace. */
export const PLAY_MS = 10000;

function Part({ c, t, w, h, uid }: { c: Chart; t: number; w: number; h: number; uid: string }) {
  switch (c.type) {
    case "columns": return <ColumnsChart c={c} t={t} w={w} h={h} uid={uid} />;
    case "line": return <LineChart c={c} t={t} w={w} h={h} uid={uid} />;
    case "area": return <AreaChart c={c} t={t} w={w} h={h} uid={uid} />;
    case "bars": return <BarsChart c={c} t={t} w={w} h={h} uid={uid} />;
    case "multiples": return <MultiplesChart c={c} t={t} w={w} h={h} uid={uid} />;
    case "ribbon": return <RibbonChart c={c} t={t} w={w} h={h} uid={uid} />;
    case "slope": return <SlopeChart c={c} t={t} w={w} h={h} uid={uid} />;
    case "stairs": return <StairsChart c={c} t={t} w={w} h={h} uid={uid} />;
    case "blocks": return <BlocksChart c={c} t={t} w={w} h={h} uid={uid} />;
    case "heat": return <HeatChart c={c} t={t} w={w} h={h} uid={uid} />;
    case "stack": return <StackChart c={c} t={t} w={w} h={h} uid={uid} />;
    case "grid100": return <Grid100Chart c={c} t={t} w={w} h={h} uid={uid} />;
    case "diverging": return <DivergingChart c={c} t={t} w={w} h={h} uid={uid} />;
    case "dots": return <DotsChart c={c} t={t} w={w} h={h} uid={uid} />;
  }
}

type Tip = { x: number; y: number; head: string; rows: string[] };

/** A mark's data-tip, "2025: Gas 42.9%; Coal 15.0%", as the hover card's heading and rows. */
export function readTip(text: string): { head: string; rows: string[] } {
  const at = text.indexOf(": ");
  return at < 0 ? { head: "", rows: [text] } : { head: text.slice(0, at), rows: text.slice(at + 2).split("; ") };
}

/** A row of the hover card: what it names in the text face, its figure (the last word) in the mono. */
function TipRow({ row }: { row: string }) {
  const at = row.lastIndexOf(" ");
  return at < 0 ? <span className="mo-tip-fig">{row}</span> : <><span>{row.slice(0, at)}</span> <span className="mo-tip-fig">{row.slice(at + 1)}</span></>;
}

/** `still`: the last frame, no motion and no replay. `bare`: the chart's marks alone at a card's size, its words left
 *  out (a card names its finding in the page's own type; nothing on the site is drawn smaller than 12 px). */
export function Stage({ f, still = false, bare = false }: { f: Finding; still?: boolean; bare?: boolean }) {
  const uid = `mo${useId().replace(/[^a-zA-Z0-9]/g, "")}`;
  const box = useRef<HTMLDivElement>(null);
  const frame = useRef<HTMLElement>(null);
  const [size, setSize] = useState<{ w: number; h: number } | null>(null);
  const [t, setT] = useState(still ? 1 : 0);
  const [run, setRun] = useState(0);            // each replay is a new run
  const [started, setStarted] = useState(false);
  const [tip, setTip] = useState<Tip | null>(null);

  // the chart's own size in real pixels: a phone's frame is drawn again for its width, not shrunk
  useEffect(() => {
    const el = box.current;
    if (!el) return;
    const read = () => { const r = el.getBoundingClientRect(); if (r.width > 0 && r.height > 0) setSize({ w: Math.round(r.width), h: Math.round(r.height) }); };
    read();
    if (typeof ResizeObserver === "undefined") return;
    const ro = new ResizeObserver(read);
    ro.observe(el);
    return () => ro.disconnect();
  }, []);

  // it plays by itself once it is in view
  useEffect(() => {
    const el = frame.current;
    if (!el || started || still) return;
    if (typeof IntersectionObserver === "undefined") { const id = setTimeout(() => setStarted(true), 0); return () => clearTimeout(id); }
    const io = new IntersectionObserver((es) => { if (es.some((e) => e.isIntersecting)) setStarted(true); }, { threshold: 0.3 });
    io.observe(el);
    return () => io.disconnect();
  }, [started, still]);

  // the ten seconds, at an even pace: t is the share of them that has passed
  useEffect(() => {
    if (!started || still) return;
    const reduced = typeof window.matchMedia === "function" && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    let raf = 0, last = 0, done = 0;
    const step = (now: number) => {
      // a frame that comes late (a hidden tab, a busy page) counts as one frame, so the pace stays even
      done += last ? Math.min(now - last, 50) : 0;
      last = now;
      const v = reduced ? 1 : Math.min(1, done / PLAY_MS);
      setT(v);
      if (v < 1) raf = requestAnimationFrame(step);
    };
    raf = requestAnimationFrame(step);
    return () => cancelAnimationFrame(raf);
  }, [started, still, run]);

  const replay = useCallback(() => { setTip(null); setT(0); setStarted(true); setRun((r) => r + 1); }, []);

  const point = (e: ReactPointerEvent<SVGSVGElement>) => {
    if (t < 1) return;
    const mark = (e.target as Element).closest("[data-tip]");
    const el = box.current;
    if (!mark || !el) { if (e.pointerType !== "touch") setTip(null); return; }
    const r = el.getBoundingClientRect();
    setTip({ x: e.clientX - r.left, y: e.clientY - r.top, ...readTip(mark.getAttribute("data-tip") ?? "") });
  };

  if (bare) {
    return (
      <svg className="mo-bare" viewBox="0 0 640 360" width="100%" role="presentation" preserveAspectRatio="xMidYMid meet" data-motion-bare={f.id}>
        <Part c={f.chart} t={1} w={640} h={360} uid={uid} />
      </svg>
    );
  }
  const w = size?.w ?? 960, h = size?.h ?? 380;
  const finished = t >= 1;
  return (
    <div className="mo-wrap" data-motion={f.id} data-motion-chart={f.chart.type} data-motion-done={finished ? "1" : "0"}>
      <figure ref={frame} className="mo-frame" aria-label={`${f.title}. ${f.sentence}`}>
        <p className="mo-kicker" aria-hidden="true"><span className="mo-erw">ERW</span> <span className="mo-research">Research</span></p>
        <h3 className="mo-title">{f.title}</h3>
        <div ref={box} className="mo-chart">
          <svg viewBox={`0 0 ${w} ${h}`} width="100%" height="100%" role="img" aria-label={f.sentence} preserveAspectRatio="xMidYMid meet"
            onPointerMove={point} onPointerDown={point} onPointerLeave={(e) => { if (e.pointerType !== "touch") setTip(null); }}>
            <Part c={f.chart} t={t} w={w} h={h} uid={uid} />
          </svg>
          {tip && finished ? (
            <div className="mo-tip" role="status" style={{ left: Math.min(Math.max(tip.x, 70), w - 70), top: tip.y }} data-motion-tip="1">
              {tip.head ? <span className="mo-tip-head">{tip.head}</span> : null}
              {tip.rows.map((r) => <span key={r} className="mo-tip-row"><TipRow row={r} /></span>)}
            </div>
          ) : null}
        </div>
        <figcaption className="mo-source" data-motion-source={finished ? "shown" : "waiting"}>{f.source}</figcaption>
      </figure>
      {still ? null : <p className="mo-controls"><button type="button" onClick={replay} data-motion-replay="1">Replay</button></p>}
    </div>
  );
}
