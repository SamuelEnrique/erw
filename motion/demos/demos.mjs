// Energy Research Warehouse (ERW), session 11801 (chain 790): the scripts of the ten-second demos (record.mjs runs them).
//
// A demo: url (the page's own address, its choices in the address where a choice is made before the recording), scroll and
// pointer (key frames at 30 a second), clicks, and what is read off the page at which frame (seen).

const h2 = (t) => `[...document.querySelectorAll('h2')].find((e) => e.textContent.trim().startsWith(${JSON.stringify(t)}))`;
const svg = (t) => `[...document.querySelectorAll('svg')].find((e) => (e.getAttribute('aria-label') || '').startsWith(${JSON.stringify(t)}))`;
const row = (t) => `[...document.querySelectorAll('button')].find((e) => e.textContent.trim().startsWith(${JSON.stringify(t)}))`;
const near = (t, n) => `${h2(t)}.closest('section').innerText.slice(0, ${n})`;

const yearBars = svg("Revenue by year");

const button = (t) => `[...document.querySelectorAll('button')].find((e) => e.textContent.trim() === ${JSON.stringify(t)})`;
const HOUR = "document.querySelector('input[aria-label=\"Hour shown\"]')";
const MAPSVG = "[...document.querySelectorAll('svg')].find((e) => e.querySelector('.erw-flow-dash'))";
const PANEL = "[...document.querySelectorAll('main *')].find((e) => e.children.length === 0 && /^Net (exports|imports) this hour/.test(e.textContent.trim()))";

export const DEMOS = {
  // 1. The flows among the authorities: the newest hour every pair holds, each dash running from the exporter to the importer.
  // 2. A day played: California's evening, the hour dragged from the night to the evening peak.
  // 3. One authority opened: who supplied California at the hour chosen.
  network: {
    title: "The power grid as a network",
    address: "erw-flame.vercel.app/network",
    source: "Source: EIA-930 hourly interchange (ERW table eia930_all_interchange), public; carbon intensity: ERW table carbon_intensity_hourly, "
      + "from EIA-930, public; batteries: EIA-930 and CAISO, public. The days and hours are on the screen.",
    url: "/grid?grid=us48&view=network&shape=map",
    ready: `!!(${MAPSVG})`,
    settle: 5000,
    clock: true,
    scroll: [
      { f: 0, y: { el: button("Map"), top: 14 } }, { f: 222, y: { el: button("Map"), top: 14 } },
      { f: 250, y: { el: PANEL, top: 150 } }, { f: 300, y: { el: PANEL, top: 150 } },
    ],
    pointer: [
      { f: 0, at: [560, 480] }, { f: 24, el: MAPSVG, dx: 0.13, dy: 0.2 }, { f: 44, el: MAPSVG, dx: 0.13, dy: 0.2 },
      { f: 66, el: MAPSVG, dx: 0.45, dy: 0.45 }, { f: 78, el: MAPSVG, dx: 0.45, dy: 0.45 },
      { f: 96, el: button("California's evening"), dx: 0.5, dy: 0.5 }, { f: 112, el: button("California's evening"), dx: 0.5, dy: 0.5 },
      { f: 130, el: HOUR, dx: 0.04, dy: 0.5 }, { f: 136, el: HOUR, dx: 0.04, dy: 0.5 },
      { f: 200, el: HOUR, dx: 0.78, dy: 0.5 }, { f: 214, el: HOUR, dx: 0.78, dy: 0.5 }, { f: 252, at: [420, 330] }, { f: 300, at: [300, 380] },
    ],
    clicks: [{ f: 104, settle: 2500 }],
    drags: [{ from: 134, to: 204 }],
    seen: [
      { f: 40, what: "the first hover", js: "document.querySelector('main').innerText.slice(700, 1500)" },
      { f: 76, what: "the second hover", js: "document.querySelector('main').innerText.slice(700, 1500)" },
      { f: 210, what: "the hour after the drag", js: "document.querySelector('main').innerText.slice(700, 3200)" },
      { f: 290, what: "the authority's panel", js: "document.querySelector('main').innerText.slice(1200, 4200)" },
    ],
  },
  // 1. A load described: 100 MW in Texas, the same in every hour (the page's own defaults), and Show.
  // 2. What it pays: the headline and the cost by year, then row by row in the All grids tab (ERCOT's and CAISO's rows only).
  // 3. The large-load rules of ERCOT's utilities, as their documents print them.
  datacenter: {
    title: "What a datacenter pays",
    address: "erw-flame.vercel.app/cost-of-power",
    source: "Source: ERW tables iso_rtm_hub_prices, iso_hub_prices_history and the ERCOT zone prices the page names, public; large-load rules: "
      + "utility_large_load_rules, from each utility's own filing. ERCOT and CAISO only.",
    url: "/cost-of-power",
    ready: `!!(${h2("What will it pay")})`,
    scroll: [
      { f: 0, y: { el: h2("Your load"), top: 26 } }, { f: 40, y: { el: h2("Your load"), top: 26 } }, { f: 54, y: { el: h2("Your load"), top: -250 } }, { f: 68, y: { el: h2("Your load"), top: -250 } },
      { f: 69, y: { el: h2("What will it pay"), top: 26 } }, { f: 100, y: { el: h2("What will it pay"), top: 26 } },
      { f: 114, y: { el: svg("Cost of power by year"), top: 330 } }, { f: 146, y: { el: svg("Cost of power by year"), top: 330 } },
      { f: 147, y: { el: "document.querySelector('table')", top: 150 } }, { f: 219, y: { el: "document.querySelector('table')", top: 150 } },
      { f: 220, y: { el: h2("Large-load rules"), top: 26 } }, { f: 240, y: { el: h2("Large-load rules"), top: 26 } },
      { f: 258, y: { el: h2("Large-load rules"), top: -190 } }, { f: 300, y: { el: h2("Large-load rules"), top: -190 } },
    ],
    pointer: [
      { f: 0, at: [430, 150] }, { f: 16, at: [240, 335] }, { f: 22, at: [240, 335] }, { f: 34, at: [150, 405] }, { f: 42, at: [150, 405] },
      { f: 58, el: button("Show"), dx: 0.5, dy: 0.5 }, { f: 68, el: button("Show"), dx: 0.5, dy: 0.5 }, { f: 69, at: [67, 510] },
      { f: 86, at: [190, 300] }, { f: 100, at: [190, 300] }, { f: 116, el: svg("Cost of power by year"), dx: 0.52, dy: 0.7 }, { f: 126, el: svg("Cost of power by year"), dx: 0.52, dy: 0.7 },
      { f: 138, el: svg("Cost of power by year"), dx: 0.84, dy: 0.85 }, { f: 146, el: svg("Cost of power by year"), dx: 0.84, dy: 0.85 }, { f: 147, at: [570, 600] },
      { f: 160, at: [330, 300] }, { f: 186, at: [560, 70] }, { f: 219, at: [560, 70] },
      { f: 236, at: [360, 420] }, { f: 262, at: [420, 400] }, { f: 300, at: [420, 430] },
    ],
    clicks: [{ f: 64, wait: `!!(${h2("What will it pay")})`, settle: 4000 }],
    run: [
      { f: 147, go: "/cost-of-power?view=allgrids&grid=ercot,caiso", ready: "!!document.querySelector('table')", settle: 3000 },
      { f: 220, go: "/cost-of-power?view=allgrids&grid=ercot,caiso&rgrid=ercot", ready: `!!(${h2("Large-load rules")})`, settle: 3000 },
    ],
    anim: [
      { from: 184, to: 214, js: "(t) => { const e = document.querySelector('table').parentElement; const w = [e, e.parentElement].find((x) => x.scrollWidth > x.clientWidth + 10) || e; w.scrollLeft = t * 520; }" },
      { from: 264, to: 290, js: "(t) => { const s = [...document.querySelectorAll('table')].find((x) => /Utility and rule/.test(x.innerText)); let w = s; while (w && w.scrollWidth <= w.clientWidth + 10) w = w.parentElement; if (w) w.scrollLeft = t * 640; }" },
    ],
    seen: [
      { f: 10, what: "the load", js: `${h2("Your load")}.closest('section,form,div').innerText.slice(0, 900)` },
      { f: 130, what: "the headline and the hover", js: near("What will it pay", 900) },
      { f: 180, what: "the All grids rows", js: "document.querySelector('table').innerText.slice(0, 3000)" },
      { f: 290, what: "the rules", js: near("Large-load rules", 2600) },
    ],
  },
  // 1. What a battery earned: the headline and the revenue by year, a hover that reads a year.
  // 2. Is it worth building: scenario A (the page's defaults) beside scenario B (the same, with a 30 percent tax credit).
  // 3. What matters most: how far each assumption moves the NPV, a hover that reads the two values.
  battery: {
    title: "What a battery earns",
    address: "erw-flame.vercel.app/cost-of-power/battery",
    source: "Source: ERW table battery_stack_monthly (ERCOT's hub and ancillary service prices), public. "
      + "100 MW, 4 hours, last twelve months November 2025 to October 2026. Costs: Lazard, June 2025; NREL ATB 2025.",
    url: "/cost-of-power/battery?bi=30",
    ready: `!!(${yearBars}) && !!(${h2("What matters most")})`,
    scroll: [
      { f: 0, y: { el: h2("What did it earn"), top: 26 } }, { f: 42, y: { el: h2("What did it earn"), top: 26 } },
      { f: 66, y: { el: yearBars, top: 250 } }, { f: 132, y: { el: yearBars, top: 250 } },
      { f: 158, y: { el: h2("Is it worth building"), top: 26 } }, { f: 206, y: { el: h2("Is it worth building"), top: 26 } },
      { f: 228, y: { el: h2("What matters most"), top: -118 } }, { f: 300, y: { el: h2("What matters most"), top: -118 } },
    ],
    pointer: [
      { f: 0, at: [560, 330] }, { f: 22, at: [215, 250] }, { f: 42, at: [215, 250] },
      { f: 70, el: yearBars, dx: 0.5, dy: 0.72 }, { f: 92, el: yearBars, dx: 0.64, dy: 0.72 },
      { f: 104, el: yearBars, dx: 0.64, dy: 0.72 }, { f: 120, el: yearBars, dx: 0.83, dy: 0.86 }, { f: 134, el: yearBars, dx: 0.83, dy: 0.86 },
      { f: 160, at: [430, 300] }, { f: 176, at: [470, 520] }, { f: 186, at: [470, 520] }, { f: 196, at: [640, 520] }, { f: 206, at: [640, 520] },
      { f: 232, el: row("Capital cost low"), dx: 0.3, dy: 0.5 }, { f: 252, el: row("Capital cost low"), dx: 0.86, dy: 0.5 }, { f: 300, el: row("Capital cost low"), dx: 0.86, dy: 0.5 },
    ],
    seen: [
      { f: 30, what: "the headline", js: near("What did it earn", 700) },
      { f: 104, what: "the hover on the revenue chart", js: `document.body.innerText.match(/20\\d\\d\\s+Energy[\\s\\S]{0,160}/)?.[0] ?? ([...document.querySelectorAll('[role=tooltip], .hover-card, [data-hover]')].map((e) => e.innerText).join(' | '))` },
      { f: 130, what: "the second hover", js: `[...document.querySelectorAll('[role=tooltip], .hover-card, [data-hover]')].map((e) => e.innerText).join(' | ')` },
      { f: 210, what: "scenario A beside B", js: near("Is it worth building", 1400) },
      { f: 270, what: "what matters most, the row under the pointer", js: near("What matters most", 1600) },
      { f: 299, what: "the last row under the pointer", js: near("What matters most", 1600) },
    ],
  },
};
