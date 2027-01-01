// Energy Research Warehouse (ERW) site, session 49506 (chain 1016, 1 January 2027): the shared kit read in the machine's own browser.
//
//   node scripts/check-kit.mjs http://localhost:3000 [--shots DIR]
//
// On /design/kit and /design/front, through the internal view, at 1440 by 900 and at 390 by 844 (a finger, not a mouse):
//   the citation card opens by click, by tap and by Enter, takes the keyboard, closes by Escape with the focus back on its mark, and stands
//   inside the window; every mark has a name and 24 px to press; a held grid's notice is seen with every card closed; nothing is wider than
//   the window; each motion piece below the fold has not played before it is reached, plays when it is, and ends on the finished picture;
//   with reduced motion nothing moves; the opening card and its page carry one view-transition name; no error in the console.
// Exit 0: all held. 1: one did not. 3: no browser here.
import fs from "node:fs";
import path from "node:path";
import { sleep, withBrowser } from "./browser.mjs";

const args = process.argv.slice(2), base = args.find((a) => /^https?:/.test(a))?.replace(/\/$/, ""), shots = args.includes("--shots") ? args[args.indexOf("--shots") + 1] : null;
if (!base) { console.error("check-kit: give the address of a running site"); process.exit(2); }
let bad = 0;
const ok = (what, held, more = "") => { if (!held) bad += 1; console.log(`${held ? "ok  " : "FAIL"} ${what}${more === "" ? "" : `: ${typeof more === "string" ? more : JSON.stringify(more)}`}`); };

const done = await withBrowser(async (b) => {
  const { evaluate, send, go } = b;
  await b.unlock(base);
  const size = async (w) => { await send("Emulation.setDeviceMetricsOverride", { width: w, height: w < 500 ? 844 : 900, deviceScaleFactor: 1, mobile: w < 500 }); await send("Emulation.setTouchEmulationEnabled", { enabled: w < 500 }); };
  const motion = (still) => send("Emulation.setEmulatedMedia", { features: [{ name: "prefers-reduced-motion", value: still ? "reduce" : "no-preference" }] });
  const key = async (k, code) => { for (const type of ["keyDown", "keyUp"]) await send("Input.dispatchKeyEvent", { type, key: k, code: k, windowsVirtualKeyCode: code, ...(k === "Enter" && type === "keyDown" ? { text: "\r" } : {}) }); };
  const shot = async (name, full) => { if (!shots) return; fs.mkdirSync(shots, { recursive: true }); const r = await send("Page.captureScreenshot", { format: "png", captureBeyondViewport: !!full }); fs.writeFileSync(path.join(shots, `${name}.png`), Buffer.from(r.data, "base64")); };
  /** the n-th mark brought to the middle of the window, and its center */
  const at = (n) => evaluate(`(() => { const m = [...document.querySelectorAll(".k-mark")].filter((e) => e.checkVisibility())[${n}]; m.scrollIntoView({ block: "center", behavior: "instant" }); const r = m.getBoundingClientRect(); return { x: r.x + r.width / 2, y: r.y + r.height / 2 }; })()`);
  const card = () => evaluate(`(() => { const k = document.querySelector(".k-card:popover-open"); if (!k) return null; const r = k.getBoundingClientRect(); return { inside: r.left >= 0 && r.top >= 0 && r.right <= innerWidth + 0.5 && r.bottom <= innerHeight + 0.5, box: [r.left, r.top, r.width, r.height].map(Math.round), focus: k === document.activeElement || k.contains(document.activeElement), text: k.innerText.replace(/\\s+/g, " "), close: ((e) => { const lum = (c) => { const [r, g, b2] = c.match(/[\\d.]+/g).map(Number).map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }); return 0.2126 * r + 0.7152 * g + 0.0722 * b2; }; return 1.05 / (lum(getComputedStyle(e).color) + 0.05); })(k.querySelector(".k-ways button")), out: ((e) => { const q = e.getBoundingClientRect(); return q.bottom <= r.bottom + 0.5 && q.top >= r.top; })(k.querySelector(".k-ways")), links: [...k.querySelectorAll("a")].map((a) => a.getAttribute("href")) }; })()`);

  for (const page of ["/design/kit", "/design/front"]) for (const w of [1440, 390]) {
    const say = `${page} at ${w}`;
    await size(w); await motion(false); await go(base + page); await sleep(500);
    const marks = await evaluate(`(() => { const all = [...document.querySelectorAll(".k-mark")].filter((e) => e.checkVisibility()); return { n: all.length, named: all.filter((e) => /^Source: ./.test(e.getAttribute("aria-label") || "")).length, looks: new Set(all.map((e) => { const s = getComputedStyle(e); return [s.width, s.height, s.borderTopWidth, s.backgroundColor].join(" "); })).size, small: all.filter((e) => { const r = e.getBoundingClientRect(), p = getComputedStyle(e, "::before"); return r.width - parseFloat(p.left) - parseFloat(p.right) < 24 || r.height - parseFloat(p.top) - parseFloat(p.bottom) < 24; }).length, wide: document.documentElement.scrollWidth - innerWidth, open: document.querySelectorAll(".k-card:popover-open").length }; })()`);
    ok(`${say}, every mark has a name, one look and 24 px to press, no card stands open, nothing wider than the window`, marks.n > 0 && marks.named === marks.n && marks.small === 0 && marks.looks === 1 && marks.open === 0 && marks.wide <= 0, marks);
    const fails = [];
    for (let n = 0; n < marks.n; n += 1) {
      const p = await at(n);
      if (w < 500) { await send("Input.dispatchTouchEvent", { type: "touchStart", touchPoints: [p] }); await send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] }); }
      else for (const type of ["mousePressed", "mouseReleased"]) await send("Input.dispatchMouseEvent", { type, ...p, button: "left", clickCount: 1 });
      await sleep(90);
      const c = await card();
      if (!c || !c.inside || !c.focus || !/Read/.test(c.text) || !c.out || c.close < 4.5 || !c.links.some((h) => h.startsWith("/data/methods/front_page"))) fails.push({ n, c });
      if (n === 1) await shot(`${page.slice(8)}-${w}-card`);
      await key("Escape", 27); await sleep(40);
      if (await card()) fails.push({ n, still: "open" });
    }
    ok(`${say}, each card opens by ${w < 500 ? "a tap" : "a click"}, inside the window, holds its words and closes by Escape`, fails.length === 0, fails.length ? fails.slice(0, 2) : `${marks.n} cards`);
    await evaluate(`[...document.querySelectorAll(".k-mark")].find((e) => e.checkVisibility()).focus()`);
    await key("Enter", 13); await sleep(90);
    const c = await card(); await key("Escape", 27); await sleep(60);
    ok(`${say}, Enter opens the card, the keyboard is in it, and Escape gives the focus back to the mark`, !!c?.focus && await evaluate(`document.activeElement?.classList.contains("k-mark") && !document.querySelector(".k-card:popover-open")`));
    await shot(`${page.slice(8)}-${w}`, true);
  }

  // the notice of a held grid, on the page with every card closed
  await size(390); await go(`${base}/design/kit`);
  const held = await evaluate(`[...document.querySelectorAll("[data-held-notice]")].filter((e) => e.checkVisibility() && !e.closest("[popover]")).map((e) => e.innerText)`);
  ok("a held grid's notice is seen with every card closed", held.length === 1 && /^license needed: /.test(held[0]), held);

  const crowd = await evaluate(`[...document.querySelectorAll("[data-kit=chart] p")].flatMap((p) => { const s = [...p.children].filter((e) => getComputedStyle(e).visibility === "visible").map((e) => { const r = document.createRange(); r.selectNodeContents(e); return r.getBoundingClientRect(); }); return s.slice(1).filter((r, i) => r.left - s[i].right < 4); }).length`);
  ok("no two names under a chart touch on a phone", crowd === 0, `${crowd} touch`);
  const alone = await evaluate(`[...document.querySelectorAll(".k-cite")].filter((e) => e.checkVisibility() && e.previousSibling?.nodeType === 3).filter((e) => { const r = document.createRange(); r.selectNodeContents(e.previousSibling); const a = [...r.getClientRects()].at(-1), m = e.querySelector(".k-mark").getBoundingClientRect(); return m.top > a.bottom; }).length`);
  ok("each mark stands on the line of its words", alone === 0, `${alone} apart`);

  // the motion: what has played, by piece
  const state = `(() => { const see = (q) => [...document.querySelectorAll(q)].map((e) => { const a = e.getAnimations()[0], top = e.closest(".k-once").getBoundingClientRect().top; return { top: Math.round(top), still: !!e.closest("[data-still]"), moves: !!a, played: a ? a.playState === "finished" || a.currentTime > 0 : null, over: a ? a.playState === "finished" : null, opacity: getComputedStyle(e).opacity, text: e.innerText ?? "" }; }); return Object.fromEntries([["count", ".k-real"], ["line", ".k-line"], ["bar", ".k-bar"], ["enter", ".k-enter"], ["dot", ".k-after"]].map(([k, q]) => [k, see(q)])); })()`;
  await size(1440); await motion(false); await go(`${base}/design/kit`); await sleep(300);
  const before = await evaluate(state), below = Object.values(before).flat().filter((e) => !e.still && e.top > 900);
  ok("a piece below the fold has not played when the page opens", below.length > 0 && below.every((e) => e.moves && !e.played), `${below.length} marks below the fold, ${below.filter((e) => e.played).length} played`);
  const ends = {};
  for (const [k, q] of [["count", ".k-real"], ["line", ".k-line"], ["bar", ".k-bar"], ["enter", ".k-enter"], ["dot", ".k-after"]]) {
    await evaluate(`document.querySelector('.k-once:not([data-still]) ${q}').closest(".k-once").scrollIntoView({ block: "center", behavior: "instant" })`);
    await sleep(k === "count" ? 250 : 120);
    if (k === "count") ends.rolling = await evaluate(`(() => { const r = document.querySelector(".k-roll"); return { shown: getComputedStyle(r).display, opacity: getComputedStyle(r).opacity, n: getComputedStyle(r.parentElement).getPropertyValue("--k-n") }; })()`);
    await shot(`motion-${k}-mid`); await sleep(1700);
    ends[k] = (await evaluate(state))[k].filter((e) => !e.still).every((e) => e.over && e.opacity === "1");
  }
  ok("each piece plays when it is reached, and ends on the finished picture", ends.count && ends.line && ends.dot && ends.bar && ends.enter, ends);
  await evaluate("scrollTo(0, 0)"); await sleep(200);
  await evaluate(`document.querySelector(".k-enter").scrollIntoView({ block: "center", behavior: "instant" })`); await sleep(150);
  ok("a piece does not play a second time", (await evaluate(state)).enter.filter((e) => !e.still).every((e) => e.over));

  await motion(true); await go(`${base}/design/kit`); await sleep(300);
  const calm = Object.values(await evaluate(state)).flat();
  ok("with reduced motion nothing moves and everything is drawn", calm.every((e) => !e.moves && e.opacity === "1") && await evaluate(`[...document.querySelectorAll(".k-roll")].every((e) => getComputedStyle(e).display === "none")`), `${calm.length} marks`);
  const twin = await evaluate(`[...document.querySelectorAll(".k-real")].map((e) => e.innerText)`);
  ok("the number and its twin say the same", twin.length === 2 && twin[0] === twin[1], twin);

  // the card that opens into its page: a click leads there and both titles carry one name
  await motion(false); await go(`${base}/design/kit`);
  const from = await evaluate(`(() => { const a = [...document.querySelectorAll("a.k-lift")].find((e) => !e.hasAttribute("data-still")); return { href: a.getAttribute("href"), name: getComputedStyle(a.querySelector("strong")).viewTransitionName, n: [...document.querySelectorAll("*")].filter((e) => getComputedStyle(e).viewTransitionName !== "none").length }; })()`);
  await evaluate(`addEventListener("pageswap", (e) => sessionStorage.setItem("k-swap", String(!!e.viewTransition))); [...document.querySelectorAll("a.k-lift")].find((e) => !e.hasAttribute("data-still")).click()`);
  await sleep(2500);
  const to = await evaluate(`({ path: location.pathname, swap: sessionStorage.getItem("k-swap"), names: [...document.querySelectorAll("*")].map((e) => getComputedStyle(e).viewTransitionName).filter((v) => v !== "none" && v !== "root") })`);
  ok("the card opens into its page by a view transition", to.path === from.href && to.swap === "true" && to.names.join() === from.name, { from, to });
  ok("no error in the console", b.errors.length === 0, b.errors.slice(0, 4).map(String));
  return true;
});
if (done === null) { console.error("check-kit: no browser on this machine"); process.exit(3); }
console.log(bad ? `${bad} did not hold` : "all held");
process.exitCode = bad ? 1 : 0;
