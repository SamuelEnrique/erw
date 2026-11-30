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
const PANELBOX = "[...document.querySelectorAll('main *')].find((e) => e.children.length === 0 && /^(California Independent System Operator|Electric Reliability Council of Texas, Inc\.)$/.test(e.textContent.trim()))";
const PLAY = "[...document.querySelectorAll('button')].find((e) => /^(Play|Pause)$/.test(e.textContent.trim()))";
const CANVAS = "document.querySelector('canvas')";
const ROW4 = "document.querySelectorAll('table tbody tr')[3]";
const PANEL = "[...document.querySelectorAll('main *')].find((e) => e.children.length === 0 && /^Net (exports|imports) this hour/.test(e.textContent.trim()))";

const link = (x) => `[...document.querySelectorAll('a')].find((e) => e.textContent.trim() === ${JSON.stringify(x)})`;
const label = (x) => `[...document.querySelectorAll('label')].find((e) => e.textContent.trim().startsWith(${JSON.stringify(x)}))`;
const radio = (name, value) => `document.querySelector('input[type=radio][name=${name}][value=${value}]')`;
const SIZE = "document.querySelector('input[name=mw]')";
const TABLE = "document.querySelector('table')";
const col = (n) => `document.querySelectorAll('table thead th')[${n}]`;
const says = (head, words) => `!!(${h2(head)}) && (${h2(head)}).closest('section').innerText.includes(${JSON.stringify(words)})`;

// Samuel's rulings of 30 November 2026: the form is B for all three, the tool is seen working, and each beat is framed on the
// part of the page in use (the camera, record.mjs). The battery and the datacenter at the page's two columns (1024 px), the
// network at a phone's width (480 px), where its words are largest beside its drawing.
// the row of three figures: its first figure's own words, found by the label above it
const CARD = (head) => `[...(${head}).closest('section').querySelectorAll('*')].find((e) => e.children.length === 0 && /^Last twelve months/.test(e.textContent.trim()))`;
const EARN = h2("What did it earn"), PAY = h2("What will it pay");
const wide = (head) => ({ w: 1000, x: 12, y: { el: head, off: 32 } });
const results = (head) => ({ w: 694, x: 326, y: { el: head, off: 22 } });
const STREAM = "document.querySelector('table')";
const recent = { w: 356, x: 656, y: { el: yearBars, off: 40 } };
const stream = { w: 366, x: 334, y: { el: STREAM, off: 2 } };
const cards = (head) => ({ w: 468, x: 322, y: { el: CARD(head), off: 22 } });
const box = (el, off) => ({ w: 326, x: 0, y: { el, off } });

export const DEMOS = {
  // 1. The page as it opens. 2. An assumption changes: the battery holds 2 hours, not 4, and the headline, the three figures, the
  // chart and the table change. 3. A second: it is scheduled day ahead, without perfect foresight. The end is the result.
  battery: {
    title: "What a battery earns",
    address: "erw-flame.vercel.app/cost-of-power/battery",
    source: "Source: ERW table battery_stack_monthly (ERCOT's hub and ancillary service prices), public. "
      + "100 MW at ERCOT's hub average, the last twelve months November 2025 to October 2026. Costs: Lazard, June 2025; NREL ATB 2025.",
    url: "/cost-of-power/battery",
    ready: `!!(${yearBars})`,
    viewport: [1024, 1024, 2.5],
    settle: 4000,
    cam: [
      { f: 0, ...wide(EARN) }, { f: 10, ...wide(EARN) }, { f: 30, ...box(link("4 hours"), 130) }, { f: 46, ...box(link("4 hours"), 130) },
      { f: 62, ...results(EARN) }, { f: 84, ...results(EARN) }, { f: 94, ...cards(EARN) }, { f: 104, ...cards(EARN) },
      { f: 118, ...box(label("Day-ahead schedule"), 150) }, { f: 142, ...box(label("Day-ahead schedule"), 150) },
      { f: 160, ...recent }, { f: 186, ...recent }, { f: 202, ...stream }, { f: 224, ...stream }, { f: 240, ...cards(EARN) }, { f: 256, ...cards(EARN) }, { f: 270, ...results(EARN) }, { f: 300, ...results(EARN) },
    ],
    pointer: [
      { f: 0, at: [520, 330] }, { f: 24, el: link("2 hours"), dx: 0.3, dy: 3 }, { f: 36, el: link("2 hours"), dx: 0.55, dy: 0.6 }, { f: 48, el: link("2 hours"), dx: 0.55, dy: 0.6 },
      { f: 66, el: EARN, dx: 0.9, dy: 0.5 }, { f: 104, el: EARN, dx: 0.9, dy: 0.5 },
      { f: 120, el: radio("strat", "dayahead"), dx: 0.5, dy: 0.5 }, { f: 126, el: radio("strat", "dayahead"), dx: 0.5, dy: 0.5 },
      { f: 134, el: button("Show"), dx: 0.5, dy: 0.5 }, { f: 144, el: button("Show"), dx: 0.5, dy: 0.5 },
      { f: 154, el: yearBars, dx: -0.03, dy: 1.06 }, { f: 164, el: yearBars, dx: 0.7, dy: 1.06 }, { f: 186, el: yearBars, dx: 0.7, dy: 1.06 }, { f: 204, el: STREAM, dx: 0.5, dy: 0.36 }, { f: 224, el: STREAM, dx: 0.5, dy: 0.36 },
      { f: 230, at: [322, 420] }, { f: 240, at: [322, 300] }, { f: 256, el: EARN, dx: 0.9, dy: 0.5 }, { f: 300, el: EARN, dx: 0.9, dy: 0.5 },
    ],
    clicks: [{ f: 40, settle: 300 }, { f: 122, settle: 300 }, { f: 138, settle: 300 }],
    hold: [{ from: 38, release: 70, wait: says("What did it earn", "2-hour battery") }, { from: 130, release: 166, wait: "location.href.includes('strat=dayahead')", settle: 4000 }],
    seen: [
      { f: 10, what: "the page as it opens (4 hours, perfect foresight)", js: near("What did it earn", 900) },
      { f: 130, what: "2 hours, perfect foresight", js: near("What did it earn", 900) },
      { f: 290, what: "2 hours, day-ahead schedule", js: near("What did it earn", 900) },
      { f: 292, what: "the revenue by year on the chart", js: `(${yearBars}).closest('section').innerText.slice(0, 700)` },
      { f: 294, what: "the table", js: "(" + TABLE + ").innerText.slice(0, 1200)" },
    ],
  },
  // 1. The map: California's evening, played. 2. The 3D network: Texas during Uri, played.
  network: {
    title: "The power grid as a network",
    address: "erw-flame.vercel.app/network",
    source: "Source: EIA-930 hourly interchange (ERW tables eia930_all_interchange, eia930_event_hourly_interchange) and demand; "
      + "carbon_intensity_daily; ercot_all_hub_prices_history. All public. The days and hours are on the screen.",
    url: "/grid?grid=us48&view=network&shape=map",
    ready: `!!(${MAPSVG})`,
    viewport: [480, 500, 2.5],
    settle: 5000,
    clock: true,
    cam: [
      { f: 0, w: 478, x: 1, y: { el: button("Map"), off: 14 } }, { f: 24, w: 478, x: 1, y: { el: button("Map"), off: 14 } },
      { f: 40, w: 478, x: 1, y: { el: HOUR, off: 16 } }, { f: 124, w: 478, x: 1, y: { el: HOUR, off: 16 } },
      { f: 136, w: 462, x: 9, y: { el: PANELBOX, off: 18 } }, { f: 149, w: 462, x: 9, y: { el: PANELBOX, off: 18 } },
      { f: 150, w: 478, x: 1, y: { el: button("Map"), off: 14 } }, { f: 174, w: 478, x: 1, y: { el: button("Map"), off: 14 } },
      { f: 190, w: 478, x: 1, y: { el: HOUR, off: 16 } }, { f: 238, w: 478, x: 1, y: { el: HOUR, off: 16 } },
      { f: 250, w: 478, x: 1, y: { el: CANVAS, off: 8 } }, { f: 266, w: 478, x: 1, y: { el: CANVAS, off: 8 } },
      { f: 278, w: 462, x: 9, y: { el: PANELBOX, off: 18 } }, { f: 300, w: 462, x: 9, y: { el: PANELBOX, off: 18 } },
    ],
    pointer: [
      { f: 0, at: [400, 330] }, { f: 16, el: button("California's evening"), dx: 0.5, dy: 0.55 }, { f: 26, el: button("California's evening"), dx: 0.5, dy: 0.55 },
      { f: 46, el: HOUR, dx: 0.06, dy: 0.5 }, { f: 50, el: HOUR, dx: 0.06, dy: 0.5 }, { f: 86, el: HOUR, dx: 0.7, dy: 0.5 }, { f: 88, el: HOUR, dx: 0.7, dy: 0.5 },
      { f: 98, el: PLAY, dx: 0.6, dy: 0.6 }, { f: 116, el: PLAY, dx: 0.6, dy: 0.6 }, { f: 122, at: [473, 24] }, { f: 136, at: [473, 200] }, { f: 149, at: [473, 300] },
      { f: 150, at: [300, 360] }, { f: 162, el: button("Texas during Uri"), dx: 0.5, dy: 0.55 }, { f: 174, el: button("Texas during Uri"), dx: 0.5, dy: 0.55 },
      { f: 196, el: HOUR, dx: 0.1, dy: 0.5 }, { f: 210, el: HOUR, dx: 0.46, dy: 0.5 }, { f: 214, el: HOUR, dx: 0.46, dy: 0.5 },
      { f: 224, el: PLAY, dx: 0.6, dy: 0.6 }, { f: 240, el: PLAY, dx: 0.6, dy: 0.6 }, { f: 256, at: [440, 440] }, { f: 300, at: [452, 470] },
    ],
    clicks: [{ f: 22, settle: 2500 }, { f: 100, settle: 300 }, { f: 168, settle: 3500 }, { f: 212, settle: 1500 }, { f: 227, settle: 300 }],
    drags: [{ from: 50, to: 88 }],
    skip: [{ f: 173, ms: 2600 }],   // the 3D view's own flight to Texas, 2.6 seconds of it, left out (a wait, as the loading is)
    run: [{ f: 150, go: "/grid?grid=us48&view=network", ready: `!!(${button("Network")})`, js: `window.scrollTo(0, ${button("Network")}.getBoundingClientRect().top + scrollY + 260)`, then: `!!(${CANVAS})`, settle: 6000 }],
    seen: [
      { f: 60, what: "the map, the first hours", js: "document.querySelector('main').innerText.slice(500, 1300)" },
      { f: 140, what: "California's panel", js: `(${PANELBOX}).parentElement.parentElement.innerText.slice(0, 900)` },
      { f: 200, what: "Texas during Uri, the first hours", js: "document.querySelector('main').innerText.slice(500, 1500)" },
      { f: 296, what: "ERCOT's panel", js: `(${PANELBOX}).parentElement.parentElement.innerText.slice(0, 900)` },
    ],
  },
  // 1. A load described: it turns off in the 100 most expensive hours of the year, and what it pays changes.
  // 2. A second change: its size, 500 MW. 3. The All grids table, ERCOT's and CAISO's rows, its columns whole.
  datacenter: {
    title: "What a datacenter pays",
    address: "erw-flame.vercel.app/cost-of-power",
    source: "Source: ERW tables ercot_zone_prices_history, ercot_all_hub_prices_history, iso_hub_prices_history and "
      + "texas_transmission_matrix, public. ERCOT and CAISO. Last twelve months November 2025 to October 2026.",
    url: "/cost-of-power",
    ready: `!!(${PAY})`,
    viewport: [1024, 1024, 2.5],
    settle: 4000,
    cam: [
      { f: 0, ...wide(PAY) }, { f: 8, ...wide(PAY) }, { f: 26, ...box(radio("run", "hours"), 110) }, { f: 42, ...box(radio("run", "hours"), 110) },
      { f: 52, ...box(button("Show"), 200) }, { f: 62, ...box(button("Show"), 200) }, { f: 78, ...results(PAY) }, { f: 102, ...results(PAY) }, { f: 111, ...cards(PAY) }, { f: 118, ...cards(PAY) },
      { f: 130, ...box(SIZE, 130) }, { f: 148, ...box(SIZE, 130) }, { f: 160, ...box(button("Show"), 200) }, { f: 168, ...box(button("Show"), 200) },
      { f: 182, ...results(PAY) }, { f: 205, ...results(PAY) }, { f: 214, ...cards(PAY) }, { f: 225, ...cards(PAY) },
      { f: 226, w: 598, x: { el: TABLE, off: 2 }, y: { el: TABLE, off: 1 } }, { f: 238, w: 598, x: { el: TABLE, off: 2 }, y: { el: TABLE, off: 1 } },
      { f: 254, w: 454, x: { el: TABLE, off: 2 }, y: { el: TABLE, off: 1 } }, { f: 262, w: 454, x: { el: TABLE, off: 2 }, y: { el: TABLE, off: 1 } },
      { f: 284, w: 454, x: { el: TABLE, off: 2 }, y: { el: ROW4, off: 30 } }, { f: 300, w: 454, x: { el: TABLE, off: 2 }, y: { el: ROW4, off: 30 } },
    ],
    pointer: [
      { f: 0, at: [560, 330] }, { f: 28, el: radio("run", "hours"), dx: 0.5, dy: 0.5 }, { f: 40, el: radio("run", "hours"), dx: 0.5, dy: 0.5 },
      { f: 52, el: button("Show"), dx: 0.5, dy: 0.5 }, { f: 64, el: button("Show"), dx: 0.5, dy: 0.5 },
      { f: 82, el: PAY, dx: 0.9, dy: 0.5 }, { f: 118, el: PAY, dx: 0.9, dy: 0.5 },
      { f: 132, el: SIZE, dx: 0.14, dy: 0.5 }, { f: 148, el: SIZE, dx: 0.14, dy: 0.5 }, { f: 160, el: button("Show"), dx: 0.5, dy: 0.5 }, { f: 170, el: button("Show"), dx: 0.5, dy: 0.5 },
      { f: 186, el: PAY, dx: 0.9, dy: 0.5 }, { f: 225, el: PAY, dx: 0.9, dy: 0.5 },
      { f: 226, el: col(1), dx: 0.9, dy: 4.4 }, { f: 262, el: col(1), dx: 0.9, dy: 4.4 }, { f: 284, el: ROW4, dx: 0.1, dy: 0.86 }, { f: 300, el: ROW4, dx: 0.1, dy: 0.86 },
    ],
    clicks: [{ f: 36, settle: 300 }, { f: 58, settle: 300 }, { f: 136, times: 3, settle: 200 }, { f: 164, settle: 300 }],
    hold: [{ from: 50, release: 88, wait: "location.href.includes('run=hours')", settle: 4000 }, { from: 156, release: 192, wait: "location.href.includes('mw=500')", settle: 4000 }],
    types: [{ f: 140, text: "5" }, { f: 143, text: "0" }, { f: 146, text: "0" }],
    run: [{ f: 226, go: "/cost-of-power?view=allgrids&grid=ercot,caiso&mw=500", ready: `!!(${TABLE})`, settle: 3500 }],
    seen: [
      { f: 6, what: "the load and what it pays, as the page opens", js: near("What will it pay", 900) },
      { f: 110, what: "off in the 100 most expensive hours", js: near("What will it pay", 1000) },
      { f: 220, what: "500 MW, off in the 100 most expensive hours", js: near("What will it pay", 1000) },
      { f: 222, what: "the chart", js: `(${svg("Cost of power by year")}).closest('section').innerText.slice(0, 500)` },
      { f: 296, what: "the All grids rows", js: "(" + TABLE + ").innerText.slice(0, 1800)" },
    ],
  },
};
