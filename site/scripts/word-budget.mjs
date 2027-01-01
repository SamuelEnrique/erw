// Energy Research Warehouse (ERW) site, session 49510 (chain 1016, 1 January 2027; Samuel's review of 30 December 2026: every page has far too
// much text). The word budget of docs/reviews/review-2026-12-31-design-roadmap.md, section 6c, and the counting of a drawn page against it.
// scripts/check-words.mjs reads the pages and prints the table; tests/test_session49510_words.py holds this file's rules.

/** Words a reader sees with nothing opened, the menu and the foot not counted: [the whole page, the first screen at 1440, the first at 390].
 *  The whole-page figure of "home" is the top of its range (250 to 350), and its first screens are the tops of theirs. A report has
 *  250 words on its first page and 150 on each screen after it. A reference page has no budget and is not read. */
export const BUDGET = {
  home: { words: 350, wide: 70, phone: 35 },
  section: { words: 400, wide: 60, phone: 35 },
  tool: { words: 300, wide: 50, phone: 30 },
  finding: { words: 300, wide: 60, phone: 40 },
  report: { words: null, first: 250, screen: 150, wide: 60, phone: 40 },
  reference: null,
};

/** The type of an address: the first line that fits. A page is a tool unless a line says otherwise. */
export const TYPES = [
  [/^\/(design\/front|home\/v2|start)?$/, "home"],
  [/^\/(data|terms|privacy)(\/|$)/, "reference"],
  [/^\/(reports\/draft|events)\/|^\/thesis\/(?!paper$)|^\/research\/\d{4}-W\d+$/, "report"],
  [/^\/(research\/card|digest|roundup)\/|^\/learn\/problems\//, "finding"],
  [/^\/(grid|board|prices|research|digest|roundup|events|thesis|thesis\/paper|deals|demos|about|tour|learn\/problems|subscribe|reports|design\/(grid|board|kit))$/, "section"],
];
export const typeOf = (address) => { const path = address.split(/[?#]/)[0]; return TYPES.find(([re]) => re.test(path))?.[1] ?? "tool"; };

/** The pages held to the budget: over it, the check fails. Every other page is warned about. A page is put here when it is built new or
 *  cut to its budget, and stays. */
export const NEW = ["/design/kit"];

/** One page of each family whose addresses carry a name, which the release list does not write out. Each is an address that stays. */
export const EXAMPLES = ["/events/uri-2021", "/thesis/us-lng-export-terminals", "/digest/2026-11-12", "/roundup/2026-W45", "/learn/problems/know-your-grid", "/research/2026-W49", "/reports/draft/ai-gigawatts"];

/** What a page may hold: a report's whole depends on how many screens tall it is at 1440. */
export function allowed(type, screens = 1) {
  const b = BUDGET[type];
  if (!b) return null;
  return { words: b.words ?? b.first + b.screen * Math.max(0, Math.ceil(screens) - 1), wide: b.wide, phone: b.phone };
}

/** One page's row: its counts against what it may hold, and how many times over the worst of the three is. */
export function judge({ page, words, wide, phone, screens }, isNew = NEW.includes(page)) {
  const type = typeOf(page), may = allowed(type, screens);
  const times = may ? Math.max(words / may.words, wide / may.wide, phone / may.phone) : 0;
  return { page, type, words, wide, phone, may, times, over: times > 1, isNew, verdict: !may ? "no budget" : times <= 1 ? "within" : isNew ? "FAIL" : "warn" };
}

const n = (v) => v.toLocaleString("en-US");
/** The table, worst first. */
export function table(rows) {
  const sorted = [...rows].sort((a, b) => b.times - a.times || a.page.localeCompare(b.page));
  const cells = sorted.map((r) => [r.page, r.type, ...["words", "wide", "phone"].map((k) => (r.may ? `${n(r[k])} of ${n(r.may[k])}` : n(r[k]))), r.may ? `${r.times.toFixed(1)}x` : "", r.verdict]);
  const all = [["page", "type", "whole page", "first, 1440", "first, 390", "worst", ""], ...cells], w = all[0].map((_, i) => Math.max(...all.map((c) => c[i].length)));
  return all.map((c) => c.map((x, i) => (i >= 2 && i <= 5 ? x.padStart(w[i]) : x.padEnd(w[i]))).join("  ").trimEnd()).join("\n");
}

/** Runs in the page. Counts the words that are drawn: a closed fold, a closed card, a hidden menu and words for a screen reader alone are
 *  not. The site's own head and foot, every menu, and what a page marks data-words="head" or "foot" are left out. A word is a run
 *  of characters with a letter or a digit in it; one drawn in two pieces ("7" and "th") is one word. */
export function measure() {
  const high = innerHeight, skip = "body > header, body > footer, nav, [data-words=head], [data-words=foot], script, style, noscript, template";
  const seen = new WeakMap();
  const shown = (e) => {
    if (!e || e === document.body) return true;
    if (seen.has(e)) return seen.get(e);
    // an element of display: contents has no box, so the browser calls it not visible; what it holds is drawn all the same
    let ok = !e.matches(skip) && (getComputedStyle(e).display === "contents" || e.checkVisibility({ visibilityProperty: true }));
    if (ok && e instanceof HTMLElement) { const s = getComputedStyle(e); if (s.position === "absolute" && e.offsetWidth <= 1 && e.offsetHeight <= 1 && s.overflow !== "visible") ok = false; else if (s.position === "absolute" && e.getBoundingClientRect().right < 0) ok = false; }
    ok = ok && shown(e.parentElement);
    seen.set(e, ok);
    return ok;
  };
  const block = (e) => { while (e && getComputedStyle(e).display.startsWith("inline") && getComputedStyle(e).display === "inline") e = e.parentElement; return e; };
  const isWord = (t) => /[\p{L}\p{N}]/u.test(t);
  let words = 0, first = 0, open = false, last = null;
  const walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), range = document.createRange();
  for (let t = walk.nextNode(); t; t = walk.nextNode()) {
    const text = t.data;
    if (!text.trim()) { if (text) open = false; continue; }
    if (!shown(t.parentElement)) continue;
    const box = block(t.parentElement), joined = open && box === last && !/^\s/.test(text);
    range.selectNodeContents(t);
    const r = range.getBoundingClientRect(), whole = r.bottom + scrollY <= high, part = !whole && r.top + scrollY < high;
    let k = 0;
    for (const m of text.matchAll(/\S+/g)) {
      const again = joined && k === 0;
      k += 1;
      if (!isWord(m[0]) || again) continue;
      words += 1;
      if (whole) first += 1;
      else if (part) { range.setStart(t, m.index); range.setEnd(t, m.index + m[0].length); const q = range.getBoundingClientRect(); if ((q.top + q.bottom) / 2 + scrollY < high) first += 1; }
    }
    const end = text.match(/\S+$/)?.[0];
    open = !!end && (isWord(end) || joined);
    last = box;
  }
  return { words, first, screens: Math.round((10 * document.documentElement.scrollHeight) / high) / 10, title: document.title, path: location.pathname + location.search };
}
