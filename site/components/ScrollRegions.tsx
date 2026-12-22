"use client";
// Session 412 (the accessibility pass, docs/reviews/accessibility-2026-10-20.md): a table or a block of code wider than
// its frame scrolls inside it (docs/brand.md, section 5), and AccessLint found seven on the pages, at 1280 px, that a
// keyboard could not scroll (WCAG 2.1.1: the battery's and the generator's tables, the cost of power's chart table, the
// contracts, demand by year, the shoulder hours' worst days, the package's install line on /data); at 390 px every wide
// table is one. One component for the site, mounted once in the layout, so a fix lands on every page: each
// scrolling box under <main> that holds nothing the keyboard can reach is made one stop of the keyboard (tabindex 0),
// a region named for what it holds (its table's caption, else its figure's or section's title), and is put back as it
// was when it no longer scrolls. The arrow keys then scroll it. Nothing is drawn; the brand's focus ring shows on it
// (app/tokens.css, data-scroll-focus). A box that already holds a link or a control is left alone: Tab reaches it.
import { usePathname } from "next/navigation";
import { useEffect } from "react";

// Session 583 (docs/reviews/accessibility-2026-10-22.md): two more kinds of box scroll by the stylesheet, not by a class,
// and AccessLint found them at 390 px that the keyboard could not reach: a chart's figure on a phone (app/tokens.css,
// section "charts": the year chart keeps its width and scrolls inside its frame; /shoulder, /storage, demand growth,
// the datacenters' grids) and a table of rendered markdown (app/globals.css, .prose-erw table: the digest, the roundup,
// /data/licenses, the resources map's file list). Each is marked only while it scrolls, as every other box is.
export const SCROLLERS = "main .overflow-x-auto, main .overflow-auto, main .overflow-x-scroll, main pre, main figure, main .prose-erw table";
export const FOCUSABLE = 'a[href], button:not([disabled]), input:not([type="hidden"]):not([disabled]), select:not([disabled]), textarea:not([disabled]), summary, [tabindex]:not([tabindex="-1"])';

/** What a scrolling box is called: its table's caption, else the title of its figure or section, else plain words. */
export function regionName(el: HTMLElement): string {
  const pick = (n: Element | null | undefined) => (n?.textContent ?? "").replace(/\s+/g, " ").trim();
  const caption = pick(el.querySelector("caption"));
  if (caption) return caption;
  const fig = pick(el.closest("figure")?.querySelector("figcaption"));
  if (fig) return fig;
  // session 1715: a heading first, the summary only where its fold has none. A selector list returns the first match in
  // the page's order, and a fold's summary comes before the heading inside it, so the name took the summary's whole text,
  // its notes run in ("Capacity and equities2 rows" on /board)
  const box = el.closest("section, details");
  const heading = pick(box?.querySelector("h2, h3") ?? box?.querySelector("summary"));
  if (heading) return heading;
  return el.tagName === "PRE" ? "Code" : "Table";
}

/** Session 30036 (row C990-3): a chart whose axis is time opens at its right edge, on its newest years, where its frame
 *  scrolls (a phone). Once a frame: this runs at every change of the page, and a reader who has scrolled is left where
 *  they are. A frame that does not scroll yet is not marked, so one opened later still gets its turn. */
export function openAtNewest(root: ParentNode = document) {
  const frames = [...root.querySelectorAll<SVGSVGElement>("main svg[data-time-axis]")].map((s) => s.closest<HTMLElement>(".overflow-x-auto, figure"))
    .filter((el): el is HTMLElement => !!el && el.dataset.openedNewest !== "1").map((el) => ({ el, over: el.scrollWidth - el.clientWidth }));
  frames.forEach(({ el, over }) => {
    if (over <= 1) return;
    el.dataset.openedNewest = "1";
    if (el.scrollLeft === 0) el.scrollLeft = over;
  });
}

export function markScrollers(root: ParentNode = document) {
  // session 428: every box's sizes are read first and the attributes written after, so the browser lays the page out
  // once, not once a box (a write between two reads forced a new layout: Lighthouse's forced reflow)
  const boxes = [...root.querySelectorAll<HTMLElement>(SCROLLERS)].map((el) => ({
    el, scrolls: el.scrollWidth > el.clientWidth + 1 || el.scrollHeight > el.clientHeight + 1,
  }));
  boxes.forEach(({ el, scrolls }) => {
    const ours = el.dataset.scrollFocus === "1";
    const reachable = !!el.querySelector(FOCUSABLE);
    if (scrolls && !reachable && !ours && !el.hasAttribute("tabindex")) {
      el.tabIndex = 0;
      el.dataset.scrollFocus = "1";
      // session 583: a figure is a stop of the keyboard and nothing more: it is already a figure named by its caption,
      // and the role of a region is not allowed on it (AccessLint, aria-allowed-role, after the first pass of the fix)
      if (el.tagName === "FIGURE") return;
      if (!el.hasAttribute("role")) { el.setAttribute("role", "region"); el.dataset.scrollRole = "1"; }
      if (!el.hasAttribute("aria-label") && !el.hasAttribute("aria-labelledby")) { el.setAttribute("aria-label", regionName(el)); el.dataset.scrollLabel = "1"; }
    } else if (ours && (!scrolls || reachable)) {
      el.removeAttribute("tabindex");
      delete el.dataset.scrollFocus;
      if (el.dataset.scrollRole) { el.removeAttribute("role"); delete el.dataset.scrollRole; }
      if (el.dataset.scrollLabel) { el.removeAttribute("aria-label"); delete el.dataset.scrollLabel; delete el.dataset.scrollName; }
    }
  });
  uniqueNames(root);
}

/** Session 583: two regions of one page never share a name (AccessLint, landmark-unique: at 390 px two tables under one
 *  heading, "Reliability" on the grid pages, or the research cards' "Method, the table of estimates", were two regions
 *  of one name, which a screen reader's list of regions cannot tell apart). A name this script or the server's
 *  scrollRegion() gave (data-scroll-label) takes its place among those that share it, "Reliability, 2 of 2"; the first
 *  words stay the table's own. A name a page wrote itself is never changed. */
export function uniqueNames(root: ParentNode = document) {
  const groups = new Map<string, HTMLElement[]>();
  root.querySelectorAll<HTMLElement>('[role="region"][aria-label], section[aria-label]').forEach((el) => {
    const key = (el.dataset.scrollName ?? el.getAttribute("aria-label") ?? "").trim().toLowerCase();
    groups.set(key, [...(groups.get(key) ?? []), el]);
  });
  groups.forEach((all) => {
    // session 1883 (docs/reviews/board-audit-2026-11-06.md, row 44): a region this script named inside a container of the
    // same name (the board's group, a section named for its title, around its one table) is not a second thing of that
    // name: "Power, by hub and zone, 2 of 2" counted the section as the first. It takes a name of its own, the container's
    // words and what it holds ("Power, by hub and zone, table"), and is not counted among the others. An element with no
    // contains() (a stand-in) is never a container, so every other page counts as it did.
    const inside = all.filter((el) => el.dataset.scrollLabel === "1" && all.some((o) => o !== el && typeof o.contains === "function" && o.contains(el)));
    const els = all.filter((el) => !inside.includes(el));
    const name = (el: HTMLElement, i: number, n: number, what = "") => {
      const base = el.dataset.scrollName ?? el.getAttribute("aria-label") ?? "";
      el.dataset.scrollName = base;
      const own = what ? `${base}, ${what}` : base;
      const words = n > 1 ? `${own}, ${i + 1} of ${n}` : own;
      if (el.getAttribute("aria-label") !== words) el.setAttribute("aria-label", words);
    };
    els.forEach((el, i) => { if (el.dataset.scrollLabel === "1") name(el, i, els.length); });
    inside.forEach((el, i) => name(el, i, inside.length, el.tagName === "PRE" ? "code" : "table"));
  });
}

export function ScrollRegions() {
  const path = usePathname();
  useEffect(() => {
    let t: ReturnType<typeof setTimeout> | undefined;
    const soon = () => { if (t) clearTimeout(t); t = setTimeout(() => { openAtNewest(); markScrollers(); }, 150); };
    // session 428: once the fonts and the charts have settled, not at once: a pass inside this effect read the boxes'
    // sizes while the page was still being laid out after it loaded, and so forced the browser to lay it out early
    soon();
    window.addEventListener("resize", soon);
    document.addEventListener("toggle", soon, true);   // a details opened: its table is laid out only now
    const main = document.querySelector("main");
    const watch = main ? new MutationObserver(soon) : null;
    if (main && watch) watch.observe(main, { childList: true, subtree: true });
    return () => { if (t) clearTimeout(t); window.removeEventListener("resize", soon); document.removeEventListener("toggle", soon, true); watch?.disconnect(); };
  }, [path]);
  return null;
}
