"use client";
// Session 30043 (chain 970, row C990-6): the brand's hover card for every server-drawn chart whose marks say their value in
// a <title> (lib/markcard.ts has the rules). Mounted once in the layout, as ScrollRegions is: at once under a mouse, and at a
// tap under a finger, where a <title> says nothing. It asks no server for anything.
import { usePathname } from "next/navigation";
import { useEffect, useRef, useState } from "react";
import { markNear, markUnder, take, wake } from "@/lib/markcard";

type Card = { words: string; x: number; y: number };

export function MarkCard() {
  const path = usePathname();
  const [card, setCard] = useState<Card | null>(null);
  const held = useRef<Element | null>(null);
  useEffect(() => {
    const drop = () => { if (held.current) wake(held.current); held.current = null; setCard(null); };
    const show = (e: Element, x: number, y: number) => {
      if (held.current !== e) { if (held.current) wake(held.current); held.current = e; }
      const words = take(e);
      setCard({ words, x, y });
    };
    const move = (ev: PointerEvent) => {
      if (ev.pointerType === "touch") return;
      const e = markUnder(ev.target instanceof Element ? ev.target : null);
      if (e) show(e, ev.clientX, ev.clientY); else if (held.current) drop();
    };
    const tap = (ev: PointerEvent) => {
      if (ev.pointerType !== "touch") return;
      const e = markNear(ev.target instanceof Element ? ev.target : null, ev.clientX, ev.clientY);
      if (e) show(e, ev.clientX, ev.clientY); else if (held.current) drop();
    };
    const key = (ev: KeyboardEvent) => { if (ev.key === "Escape" && held.current) drop(); };
    const scroll = () => { if (held.current) drop(); };
    document.addEventListener("pointermove", move, { passive: true });
    document.addEventListener("pointerup", tap, { passive: true });
    document.addEventListener("keydown", key);
    document.addEventListener("scroll", scroll, { passive: true, capture: true });
    return () => {
      document.removeEventListener("pointermove", move);
      document.removeEventListener("pointerup", tap);
      document.removeEventListener("keydown", key);
      document.removeEventListener("scroll", scroll, { capture: true });
      drop();
    };
  }, [path]);
  if (!card) return null;
  // beside the pointer, kept on the screen: to its left past the middle, above it past the middle
  const right = card.x > window.innerWidth / 2, low = card.y > window.innerHeight / 2;
  return (
    <div className="pointer-events-none fixed z-30 max-w-[260px] border border-rule bg-paper px-3 py-2 text-xs text-ink" data-mark-card="1" aria-hidden="true"
      style={{ [right ? "right" : "left"]: right ? window.innerWidth - card.x + 12 : card.x + 12, [low ? "bottom" : "top"]: low ? window.innerHeight - card.y + 12 : card.y + 12 }}>
      {card.words}
    </div>
  );
}
