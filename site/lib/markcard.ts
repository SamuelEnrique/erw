// Session 30043 (chain 970, row C990-6 of the launch audit): the mark of a chart under a pointer or a finger, and its words.
// Nine charts on six pages answered only through the browser's own <title>: late under a mouse, never under a finger. The
// words are the ones the server wrote in the mark's <title>; nothing is computed here. A chart with a card of its own (the
// brand's bar chart, SeriesChart, the hourly charts) is left to it.

/** A chart that draws its own card, or a drawing that is no chart of this kind. */
export const OWN_CARD = "[data-bars-hover], [data-chart-card], [role=application], button, a[href]";
/** How far from a mark a finger may land and still mean it, in pixels. */
export const FINGER = 28;

const titleOf = (e: Element): Element | null => {
  for (const c of Array.from(e.children)) if (c.tagName.toLowerCase() === "title") return c;
  return null;
};
const wordsOf = (e: Element): string => (e.getAttribute("data-mark-words") ?? titleOf(e)?.textContent ?? "").trim();

/** The mark itself: the nearest element from the target up to its drawing that carries words. The drawing's own title is the chart's name, not a mark's. */
export function markUnder(target: Element | null): Element | null {
  const svg = target?.closest("svg");
  if (!target || !svg || target === svg || !svg.closest("main") || svg.closest(OWN_CARD)) return null;
  for (let e: Element | null = target; e && e !== svg; e = e.parentElement) if (wordsOf(e)) return e;
  return null;
}

/** For a finger: the mark under it, else the nearest of the drawing within FINGER pixels. A thin bar is a hard thing to hit. */
export function markNear(target: Element | null, x: number, y: number): Element | null {
  const hit = markUnder(target);
  const svg = target?.closest("svg");
  if (hit || !target || !svg || !svg.closest("main") || svg.closest(OWN_CARD)) return hit;
  let best: Element | null = null, far = FINGER;
  for (const t of Array.from(svg.querySelectorAll("title, [data-mark-words]"))) {
    const e = t.tagName.toLowerCase() === "title" ? t.parentElement : t;
    if (!e || e === svg) continue;
    const r = e.getBoundingClientRect();
    const d = Math.hypot(Math.max(r.left - x, 0, x - r.right), Math.max(r.top - y, 0, y - r.bottom));
    if (d < far) { best = e; far = d; }
  }
  return best;
}

/** The mark's words, with the browser's own tooltip put to sleep while the card stands (two would show); `wake` puts it back. */
export function take(e: Element): string {
  const words = wordsOf(e), t = titleOf(e);
  if (t && t.textContent) { e.setAttribute("data-mark-words", words); t.textContent = ""; }
  return words;
}
export function wake(e: Element): void {
  const words = e.getAttribute("data-mark-words"), t = titleOf(e);
  if (words !== null && t && !t.textContent) t.textContent = words;
  e.removeAttribute("data-mark-words");
}
