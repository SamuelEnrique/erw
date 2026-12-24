"use client";
// Energy Research Warehouse (ERW) site, chain 1002 (session 44045): on a phone, a tool in the newspaper look opens on its answer. Its panel of
// choices is taken out of the way and one bar at the foot of the screen opens it over the page. The panel is the tool's own, found
// in the page and never copied, so its fields, links and form work as they do on a desk. Without this script it stands where it was.
import { useEffect, useRef, useState } from "react";

const PANEL = '.brand-a [class*="lg:grid-cols-["]:not([data-ev-one-screen]) > :first-child:not(:only-child), .brand-a .research-find';
/** The scale of a drawing that is wider than its frame stays at the left as the drawing slides under it, and so does its key. The held copy is the
 *  last thing in the drawing, over a white strip; a screen reader reads the drawing's own label and not its parts. */
function hold(box: HTMLElement, svg: SVGSVGElement) {
  const view = svg.viewBox.baseVal, scale = svg.getBoundingClientRect().width / (view.width || 1); if (!view.width || !scale) return;
  const own = [...svg.querySelectorAll<SVGTextElement>('text[text-anchor="end"]')].filter((t) => !t.closest(".held") && Number(t.getAttribute("x")) < 80), key = svg.querySelector("[data-direct-labels]");
  let g = svg.querySelector<SVGGElement>(":scope > g.held");
  if (own.length) {
    const says = own.map((t) => t.textContent + "@" + t.getAttribute("y")).join("|"), edge = Math.max(...own.map((t) => Number(t.getAttribute("x")))) + 5, top = key ? 22 : 0;
    if (!g || g.dataset.says !== says) {
      g?.remove(); g = document.createElementNS("http://www.w3.org/2000/svg", "g"); g.setAttribute("class", "held"); g.dataset.says = says;
      const white = document.createElementNS("http://www.w3.org/2000/svg", "rect"); Object.entries({ x: -8, y: top, width: edge + 8, height: view.height - top, fill: "#fff" }).forEach(([k, v]) => white.setAttribute(k, String(v)));
      g.append(white, ...own.map((t) => t.cloneNode(true)));
    }
    if (svg.lastElementChild !== g) svg.append(g);
  }
  const at = Math.round(box.scrollLeft / scale); g?.setAttribute("transform", `translate(${at} 0)`); box.style.setProperty("--slide", String(at));
  if (key) svg.querySelectorAll<SVGTextElement>(':scope > text[y="14"]').forEach((t) => t.setAttribute("transform", `translate(${at} 0)`));
}
/** Two faults a stylesheet cannot mend. A drawing wider than a phone opens on its newest years, not its oldest; and a date under a chart
 *  that would print over the one before it is left out (it is still on hover and in the chart's table). Both are done again when a tool redraws. */
function tidy(page: HTMLElement) {
  const seen = new WeakSet<Element>(); let due = 0; const slide = (q: HTMLElement) => q.querySelectorAll<SVGSVGElement>("svg[viewBox]").forEach((g) => { if (g.getBoundingClientRect().width > q.clientWidth) hold(q, g); });
  const run = () => {
    due = 0;
    page.querySelectorAll<HTMLElement>("figure, .overflow-x-auto").forEach((q) => { if (!seen.has(q) && q.scrollWidth > q.clientWidth + 8 && !q.querySelector("table svg") && [...q.querySelectorAll("svg")].some((g) => g.getBoundingClientRect().width > q.clientWidth)) { seen.add(q); q.scrollLeft = q.scrollWidth; q.addEventListener("scroll", () => slide(q), { passive: true }); } if (seen.has(q)) slide(q); });
    page.querySelectorAll<SVGSVGElement>("svg[data-plot-left], svg[data-chart]").forEach((svg) => {
      const lines = new Map<string, SVGTextElement[]>();
      svg.querySelectorAll<SVGTextElement>("text").forEach((t) => { const y = t.getAttribute("y"); if (!y || t.getAttribute("transform") || !/^\d/.test(t.textContent ?? "")) return; lines.set(y, [...(lines.get(y) ?? []), t]); });
      lines.forEach((row) => { if (row.length < 3) return; const at = row.map((t) => t.getBoundingClientRect()); if (!at[0].width) return; let k = 1;
        while (k < row.length && at.some((r, i) => i % k === 0 && i + k < row.length && at[i + k].left < r.right + 10)) k += 1;
        row.forEach((t, i) => { const v = i % k ? "hidden" : ""; if (t.style.visibility !== v) t.style.visibility = v; }); });
    });
  };
  const soon = () => { if (!due) due = requestAnimationFrame(run); }, eye = new MutationObserver(soon); eye.observe(page, { childList: true, subtree: true }); addEventListener("resize", soon); soon(); void document.fonts?.ready.then(soon);
  return () => { eye.disconnect(); removeEventListener("resize", soon); cancelAnimationFrame(due); };
}
export function Choices() {
  const [panel, setPanel] = useState<HTMLElement | null>(null), [open, setOpen] = useState(false), bar = useRef<HTMLButtonElement>(null);
  useEffect(() => {
    const found = [...document.querySelectorAll<HTMLElement>(PANEL)].find((q) => !q.matches("[data-ask-panel]") && q.querySelector("input, select, a, button") && /^(choose|your |inputs|filter|assumptions|find)/i.test(q.textContent?.trim() ?? ""));
    const here = document.querySelector<HTMLElement>('.paper-mast nav a[aria-current="page"]'), line = here?.parentElement;
    if (here && line) line.scrollLeft = here.offsetLeft - line.offsetLeft - 40;
    if (found) { found.id ||= "choices"; setPanel(found); }
  }, []);
  useEffect(() => { const page = document.querySelector<HTMLElement>(".np.look .brand-a"); return page ? tidy(page) : undefined; }, []);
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
