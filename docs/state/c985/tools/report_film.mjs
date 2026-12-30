// Chain 985 (session 33065): what a reader does in twenty seconds with the report view, for record10.mjs --steps. Picture i is i/30 s.
// The pointer is drawn, since a film of a page carries none; every press and move is a real one.
const S = (s) => Math.round(s * 30), ease = (t) => (t < 0.5 ? 2 * t * t : 1 - (-2 * t + 2) ** 2 / 2);
let x = 900, y = 420, from = null, goal = null, base = 0, dist = 0;
const at = (sel, n = 0) => `(() => { const e = [...document.querySelectorAll(${JSON.stringify(sel)})].filter((q) => { const b = q.getBoundingClientRect(); return b.width && b.top > 60 && b.bottom < innerHeight - 20 || q.getAttribute('role') === 'tab'; })[${n}]; const b = e.getBoundingClientRect(); return [b.x + b.width / 2, b.y + b.height / 2]; })()`;
// [from s, to s, what, ...]
const PLAN = [
  [1.2, 2.6, "scroll", 420], [2.8, 3.5, "move", at("#panel-overview a[data-src]", 3)], [4.9, 5.4, "move", at("#tab-economics")], [5.5, 5.5, "press"],
  [6.3, 7.8, "scroll", 760], [8.0, 8.5, "move", at("#tab-market")], [8.6, 8.6, "press"], [9.0, 10.3, "to", '[data-report-chart="s2m"]'],
  [10.4, 10.9, "move", `(() => { const b = document.querySelector('[data-report-chart="s2m"] [tabindex] > svg').getBoundingClientRect(); return [b.x + 90, b.y + 200]; })()`],
  [10.9, 13.0, "move", `(() => { const b = document.querySelector('[data-report-chart="s2m"] [tabindex] > svg').getBoundingClientRect(); return [b.x + 800, b.y + 200]; })()`],
  [13.2, 13.7, "move", at("#tab-companies")], [13.8, 13.8, "press"], [14.5, 14.9, "move", at("#tab-capital")], [15.0, 15.0, "press"],
  [15.4, 16.0, "move", at("#panel-capital a[data-src]", 2)], [16.7, 16.7, "press"], [17.6, 18.2, "move", `(() => { const b = document.querySelector('#panel-sources button').getBoundingClientRect(); return [b.x + b.width / 2, b.y + b.height / 2]; })()`], [18.5, 18.5, "press"],
];
export async function step(h, i) {
  if (i === 0) await h.evaluate(`(() => { const p = document.createElement('div'); p.id = 'film-pointer'; p.style.cssText = 'position:fixed;left:0;top:0;z-index:9999;pointer-events:none'; p.innerHTML = '<svg width="22" height="26" viewBox="0 0 22 26"><path d="M2 2v18l5-4.6 3.4 7.6 3.4-1.5-3.4-7.4H17z" fill="#2E2D29" stroke="#FFF" stroke-width="1.6"/></svg>'; document.body.appendChild(p); return 1; })()`);
  for (const [a, b, what, how] of PLAN) {
    if (i < S(a) || i > S(b)) continue;
    const t = S(b) === S(a) ? 1 : ease((i - S(a)) / (S(b) - S(a)));
    if (what === "press") { for (const type of ["mousePressed", "mouseReleased"]) await h.send("Input.dispatchMouseEvent", { type, x, y, button: "left", clickCount: 1 }); continue; }
    if (what === "move") { if (i === S(a)) { from = [x, y]; goal = await h.evaluate(how); } x = from[0] + (goal[0] - from[0]) * t; y = from[1] + (goal[1] - from[1]) * t; await h.send("Input.dispatchMouseEvent", { type: "mouseMoved", x, y }); continue; }
    if (i === S(a)) { base = await h.evaluate("scrollY"); dist = what === "scroll" ? how : (await h.evaluate(`document.querySelector(${JSON.stringify(how)}).getBoundingClientRect().top`)) - 130; }
    await h.evaluate(`scrollTo({ top: ${base + dist * t}, behavior: 'instant' })`);
  }
  await h.evaluate(`(document.getElementById('film-pointer').style.transform = 'translate(${x - 2}px,${y - 2}px)', 1)`);
}
