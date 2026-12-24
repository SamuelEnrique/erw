"use client";
// Energy Research Warehouse (ERW) site, chain 1002 (session 44045): on a phone, a tool in the newspaper look opens on its answer. Its panel of
// choices is taken out of the way and one bar at the foot of the screen opens it over the page. The panel is the tool's own, found
// in the page and never copied, so its fields, links and form work as they do on a desk. Without this script it stands where it was.
import { useEffect, useRef, useState } from "react";

const PANEL = '.brand-a [class*="lg:grid-cols-["]:not([data-ev-one-screen]) > :first-child:not(:only-child)';
export function Choices() {
  const [panel, setPanel] = useState<HTMLElement | null>(null), [open, setOpen] = useState(false), bar = useRef<HTMLButtonElement>(null);
  useEffect(() => {
    const found = [...document.querySelectorAll<HTMLElement>(PANEL)].find((q) => q.querySelector("input, select, a, button") && /^(choose|your |inputs|filter|assumptions)/i.test(q.textContent?.trim() ?? ""));
    const here = document.querySelector<HTMLElement>('.paper-mast nav a[aria-current="page"]'), line = here?.parentElement;
    if (here && line) line.scrollLeft = here.offsetLeft - line.offsetLeft - 40;
    if (found) { found.id ||= "choices"; setPanel(found); }
  }, []);
  useEffect(() => {
    if (!panel) return;
    panel.dataset.choices = open ? "open" : "shut";
    if (!open) return;
    const shut = (e: KeyboardEvent) => { if (e.key === "Escape") { setOpen(false); bar.current?.focus(); } };
    panel.tabIndex = -1; panel.scrollTop = 0; panel.focus(); document.addEventListener("keydown", shut);
    return () => document.removeEventListener("keydown", shut);
  }, [panel, open]);
  return panel ? <button ref={bar} type="button" className="choices-bar" aria-expanded={open} aria-controls={panel.id} onClick={() => setOpen(!open)}><span>{open ? "Back to the answer" : "Change the choices"}</span></button> : null;
}
