// Chain 1001 (session 43700): what a reader does with the price board, tried in the browser; check.mjs calls this for the board.
//   every price's button names a price the board's file holds; a press opens its history with the same figure, its date and its source; the ranges, the finder, the states' choice,
//   the address, Escape, and a finger at 390. No figure of a held grid is on the page.
import fs from "node:fs";
export default async function ({ h, say, text, load, mid, mouse, click, key, tap, shot, sleep }) {
  const doc = JSON.parse(fs.readFileSync(new URL("../../../../site/data/design1001/board_open.json", import.meta.url), "utf8")), n = Object.keys(doc.rows).length;
  await load(1440, 900);
  const ids = () => h.evaluate("[...new Set([...document.querySelectorAll('[data-price]')].map((e) => e.dataset.price))]");
  const seen = new Set(await ids());
  { const none = [...seen].filter((x) => !doc.rows[x]); say("every price on the page is in the file", none.length === 0, none.slice(0, 5).join(" ") || `${seen.size} on the first view`); }
  { const k = await h.evaluate("document.querySelectorAll('.t-pick button').length"); for (let i = 0; i < k; i += 1) { await h.evaluate(`document.querySelectorAll('.t-pick button')[${i}].click()`); await sleep(60); for (const x of await ids()) seen.add(x); }
    const gone = Object.keys(doc.rows).filter((x) => !seen.has(x)); say(`all ${n} prices have a button somewhere on the page`, gone.length === 0, gone.length ? `${gone.length} have none: ${gone.slice(0, 6).join(" ")}` : `${seen.size}`); }
  await load(1440, 900);
  const wait = async () => { for (let i = 0; i < 40; i += 1) { if (await h.evaluate("!!document.querySelector('.q-panel .q-pic, .q-panel .q-wait button')")) return; await sleep(120); } };
  { await click(".b-week li:nth-child(1) [data-price]"); await wait(); const a = await text(".b-week li:nth-child(1) [data-price]"), b = await text(".q-now b"); say("a press opens the price's history, with the same figure", a.trim() === b.trim() && a !== "", `${a} and ${b}`); say("with a source and a date", (await text(".q-src")).length > 60 && (await text(".q-now time")).length > 3, `${await text(".q-now time")}; ${await text(".q-src")}`); await shot("panel.png");
    const d = () => h.evaluate("document.querySelector('.q-panel path').getAttribute('d').length"); const one = await d(); await h.evaluate("[...document.querySelectorAll('.q-tools li button')].at(-1).click()"); await sleep(250); say("All draws more than a year", (await d()) > one * 2, `${one} and ${await d()}`); await shot("panel_all.png");
    const [x, y] = await mid(".q-panel .q-pic"); await mouse(x, y); const w = await text(".q-panel .q-say"); await mouse(x + 200, y); say("the mouse reads a day", w !== (await text(".q-panel .q-say")), `${w}; ${await text(".q-panel .q-say")}`);
    say("the address names the price", /price=/.test(await h.evaluate("location.search")), await h.evaluate("location.search")); await key("Escape"); await sleep(150); say("Escape shuts it", !(await h.evaluate("!!document.querySelector('.q-panel')")) && !/price=/.test(await h.evaluate("location.search")), "shut"); }
  { await h.evaluate("document.querySelector('.q-find input').focus()"); await h.send("Input.insertText", { text: "propane ohio" }); await sleep(700); const t = await text(".q-found"); say("find propane in Ohio", /Propane/.test(t) && /Ohio/.test(t), t); await shot("find.png"); await key("ArrowDown"); await h.evaluate("document.activeElement.click()"); await wait(); say("and open it", /Propane/.test(await text(".q-panel h2")), await text(".q-panel")); await key("Escape"); }
  { const bad = []; const pick = [...seen].filter((_, i) => i % 97 === 0); for (const x of pick) { await load(1440, 900, `?price=${x}`); await wait(); if (!(await h.evaluate("!!document.querySelector('.q-panel .q-pic')"))) bad.push(x); } say(`the address opens a price, ${pick.length} tried over every group`, bad.length === 0, bad.join(" ") || "all opened"); }
  { await load(1440, 900); const a = await text(".t-map figcaption"); await click(".t-pick div:nth-child(2) li:nth-child(1) button"); say("choose gas at home on the states", a !== (await text(".t-map figcaption")) && /gas/.test(await text(".t-map figcaption")), await text(".t-map figcaption")); await shot("states_gas.png"); }
  { const t = await h.evaluate("document.querySelector('.front').innerHTML"); const m = t.match(/(nyiso|isone|pjm|miso)-[a-z0-9-]+/i); say("no held grid's price is in the page", !m, m?.[0] ?? "none"); }
  await h.send("Emulation.setTouchEmulationEnabled", { enabled: true }); await load(390, 844); await sleep(900);
  { await tap(".b-week li:nth-child(2) [data-price]"); await wait(); say("a finger opens a price", (await text(".q-now b")) !== "", await text(".q-now")); await shot("phone_panel.png"); await tap(".q-shut"); say("and shuts it", !(await h.evaluate("!!document.querySelector('.q-panel')")), "shut"); }
  { await tap(".t-map li:nth-child(5) button"); await wait(); say("a finger opens a state", /./.test(await text(".q-now b")), `${await text(".q-panel h2")}, ${await text(".q-where")}`); }
}
