"use client";
// Chain 985 (session 33001): the one clock a design direction's motion runs on. It calls `frame(dt)` while playing, with
// the milliseconds since the last frame (at most 64, so a tab that was away does not jump). It stands still when the
// reader's system asks for less motion, when the tab is hidden, and when the drawing is off the screen.
import { useEffect, useRef, useState, useSyncExternalStore, type RefObject } from "react";

const Q = "(prefers-reduced-motion: reduce)";
const subscribe = (f: () => void) => { const m = matchMedia(Q); m.addEventListener("change", f); return () => m.removeEventListener("change", f); };
export const useCalm = () => useSyncExternalStore(subscribe, () => matchMedia(Q).matches, () => false);

export function useFrames(on: boolean, seen: RefObject<Element | null>, frame: (dt: number) => void) {
  const cb = useRef(frame);
  useEffect(() => { cb.current = frame; });
  const [inView, setInView] = useState(true);
  useEffect(() => {
    const el = seen.current;
    if (!el) return;
    const o = new IntersectionObserver(([e]) => setInView(e.isIntersecting), { threshold: 0.05 });
    o.observe(el);
    return () => o.disconnect();
  }, [seen]);
  useEffect(() => {
    if (!on || !inView) return;
    let id = 0, last = performance.now();
    const tick = (t: number) => {
      const now = performance.now();
      if (!document.hidden) cb.current(Math.min(64, now - last));
      last = now;
      id = requestAnimationFrame(tick);
      void t;
    };
    id = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(id);
  }, [on, inView]);
}

/** Where the hand stands when a reader moves it: the hour under the pointer or the one a range input holds. */
export function useHand(n: number, start = 0) {
  const [t, setT] = useState(start);          // hours, a fraction while it runs
  return { t, setT, i: Math.min(n - 1, Math.max(0, Math.floor(t))) };
}
