// Chain 900, part B: Monday's path walked on a local build as a first-time viewer would (internal view), in headless
// Chrome over the DevTools protocol (runs/c860/walklib.mjs). Nothing is submitted: Ask's button and Research's box are
// not pressed (no model is called); the typed Research question is checked offline by runs/c900/research_check.py.
//   node runs/c900/walk_monday.mjs http://localhost:4917 runs/c900/walk
import { walk } from "../c860/walklib.mjs";
const base = process.argv[2] || "http://localhost:4917";
const out = process.argv[3] || "runs/c900/walk";
const flat = (s) => String(s).replace(/\s+/g, " ").trim();
const around = (t, key, before = 0, after = 700) => { const i = t.indexOf(key); return i < 0 ? `[not found: ${key}]` : flat(t.slice(Math.max(0, i - before), i + after)); };

process.exit(await walk(base, out, async (h) => {
  for (const w of [1440, 1280]) {
    await h.size(w, 900);
    // 1. the battery decision, both carbon rows
    let ms = await h.go("/cost-of-power/battery", 4000);
    let m = await h.measure();
    h.say(`[${w}] 1 battery: settle ${ms} ms; title ${m.title}; scroll ${m.pageW} of ${m.vw}; h1 ${JSON.stringify(m.h1)}`);
    let t = await h.text(`1-battery-${w}`);
    if (w === 1440) {
      await h.shot("1-battery-first-1440");
      h.say("1 cards: " + around(t, "Is it worth building?", 0, 200));
      h.say("1 CO2 avg: " + around(t, "CO2 avoided, last twelve months", 0, 260));
      h.say("1 CO2 marginal: " + around(t, "at the marginal rate", 120, 300));
      await h.shotOf("1-battery-co2-rows-1440", `[...document.querySelectorAll("tr")].find((r) => r.innerText.includes("marginal rate"))?.closest("table")`);
    }
    // 2. Decisions
    ms = await h.go("/internal/decisions", 3000);
    m = await h.measure();
    h.say(`[${w}] 2 decisions: settle ${ms} ms; scroll ${m.pageW} of ${m.vw}; h1 ${JSON.stringify(m.h1)}; h2 ${JSON.stringify(m.h2.slice(0, 8))}`);
    t = await h.text(`2-decisions-${w}`);
    if (w === 1440) {
      await h.shot("2-decisions-first-1440");
      let k = 0, i = -1;
      while ((i = t.indexOf("marginal rate", i + 1)) >= 0 && k < 12) { h.say(`2 marginal ${++k}: ` + flat(t.slice(Math.max(0, i - 220), i + 60))); }
    }
    // 3. Research: the box is read, a question typed, nothing submitted
    ms = await h.go("/internal/research", 3000);
    m = await h.measure();
    h.say(`[${w}] 3 research: settle ${ms} ms; scroll ${m.pageW} of ${m.vw}; h1 ${JSON.stringify(m.h1)}`);
    t = await h.text(`3-research-${w}`);
    if (w === 1440) {
      await h.shot("3-research-first-1440");
      const box = `document.querySelector("textarea, input[type=text], input[type=search]")`;
      const typed = await h.set(box, "In which hours of the year does a 2-hour battery in Texas earn half of its revenue?");
      h.say(`3 typed into the box (not submitted): ${typed}`);
      h.say("3 buttons: " + JSON.stringify((await h.controls()).filter((c) => c.tag === "button").map((c) => c.label).slice(0, 10)));
      h.say("3 card: " + around(t, "WHERE A TEXAS 2-HOUR BATTERY EARNS HALF ITS REVENUE", 0, 900));
      await h.shotOf("3-research-card-1440", `[...document.querySelectorAll("article, section, div")].find((e) => e.innerText.startsWith("WHERE A TEXAS 2-HOUR BATTERY") && e.innerText.length < 6000)`);
    }
    // 4. Ask: the page and its stored answer; the button is not pressed
    ms = await h.go("/ask", 3000);
    m = await h.measure();
    h.say(`[${w}] 4 ask: settle ${ms} ms; scroll ${m.pageW} of ${m.vw}; h1 ${JSON.stringify(m.h1)}`);
    t = await h.text(`4-ask-${w}`);
    if (w === 1440) {
      await h.shot("4-ask-first-1440");
      h.say("4 examples: " + JSON.stringify((await h.controls()).filter((c) => c.tag === "button").map((c) => c.label).slice(0, 8)));
      h.say("4 stored: " + around(t, "stored as given", 400, 700));
    }
    // 5. the Grid tool's network view
    ms = await h.go("/grid?grid=ercot&view=network", 5000);
    m = await h.measure();
    h.say(`[${w}] 5 grid network: settle ${ms} ms; scroll ${m.pageW} of ${m.vw}; h1 ${JSON.stringify(m.h1)}; h2 ${JSON.stringify(m.h2.slice(0, 8))}`);
    t = await h.text(`5-grid-network-${w}`);
    if (w === 1440) {
      await h.shot("5-grid-network-first-1440");
      h.say("5 text: " + flat(t.slice(0, 1200)));
    }
  }
}));
