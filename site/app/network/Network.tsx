"use client";
// Session 49 (session 42's B4): the 3D grid network. 3d-force-graph draws the balancing authorities at the fixed
// positions of the snapshot (data/grid_network.json, warehouse/derived/grid_network.py), never re-settled; each hour of
// the 168 is a frame: link width and particle speed follow the hour's MW, particles run in the direction of flow.
// Session 68: the network as a tool, its look unchanged (free-floating, light, names on hover, carbon intensity as the
// sphere color at all times). Four Watch buttons set the time range, move the camera to the grid a story is about and
// play: the live week, California's evening (the newest complete Pacific day, batteries on), Texas during Uri and the
// June 2025 heat (public/network/story_<event>.json, warehouse/derived/network_stories.py). Clicking a grid opens a panel
// beside the network (Escape or its button closes it): the hour's net imports and who supplies them, the hub price, carbon
// intensity, the last twelve months from ba_supply_monthly (lib/basupply.ts), and for ERCOT and CAISO a link to what a
// battery earns there. The selected grid and its ties stay as they are and the rest is dimmed; nobody's color changes. The
// Batteries switch (off by default) draws one thin ring around each grid whose batteries are reported for the hour shown,
// fuller as they discharge and emptier as they charge.
// Session 93, version 3, behind the `v3` prop (the live page passes none and is as it was): a date picker and "Play the
// year" replay any day since 2019 from the daily interchange history (public/network/daily_<year>.json, a frame per day);
// the address holds the view, the moment, the grid and the switches (lib/networkV3.ts), so a view can be shared as a
// link; a Prices switch (off by default) draws a second, outer ring whose weight follows the hub price, for the grids
// with a public price held for the moment shown; and "Trace the power" lists, in the panel, the selected grid's suppliers
// over the period shown and their suppliers, two steps, with shares. The look is unchanged.
// Session 180: a second shape of the same page, "Map" beside "Network" at the top (v3 only). The network is the default
// and is drawn exactly as before; the map (NetworkMap.tsx) draws the same grids on the ground from this component's own
// view, hour, selection and colors, and opens the same panel. The shape is kept in the address (lib/networkMap.ts): an
// address without it is the network. The 3D scene is built only while the network is the shape shown.
// Session 266 (the owner's task of 14 October 2026): a third shape, "Gravity" (NetworkGravity.tsx, lib/networkGravity.ts):
// the Lower 48 at the center, the seven ISO grids around it, each sized by its net generation in the hour shown and
// pulled in by its net imports; the same hour, selection, colors, hover card and panel as the other two.
import { SiteLink as Link } from "@/components/SiteLink";  // session 67: every link passes the release gate
import dynamic from "next/dynamic";
import { useCallback, useEffect, useMemo, useRef, useState, useSyncExternalStore } from "react";
import { Num } from "@/components/Num";
import { shown } from "@/lib/format";
import { HEADLINE, MEASURES, SPREAD, type Measure, type Supply } from "@/lib/basupply";
import { clampDay, dayFrame, easternHours, eveningDay, newestBatteryFrame, parseShared, priceWeight, sharedQuery, trace as tracePower, type Daily, type DailyIndex, type ViewKey, PAUSED_PRICE, PAUSED_WORDS, HELD_PRICE, HELD_WORDS, monthSpan, type Complete } from "@/lib/networkV3";
import { netOf, parseShape, reportedBy, withShape, type Shape } from "@/lib/networkMap";
import { tieStoryNote } from "@/lib/tiereports";
import type { MapFigures, MapFrame } from "./NetworkMap";
import { useBaRegions } from "@/components/grid/BaRegions";
import { AuthorityFacts } from "@/components/grid/AuthorityFacts";
import { PriceControls, priceLine, priceRange as mapPriceRange, priceValue, usePricesMap, type PriceMeasure } from "@/components/grid/MapPrice";
import { netFromPage, netToPage } from "@/lib/gridtool";
import { useInternal } from "@/components/Internal";
import { useReviewer } from "@/components/Reviewer";
import { heldWord } from "@/lib/reviewer";  // chain 800, session 14100 (audit F5)
import { GRAVITY_CENTER, GRAVITY_GRIDS, netImportAt, notDrawnWords } from "@/lib/networkGravity";
// chain 800, session 13094 (the laptop's audit rows LA58, LA61, LA63): the hour's notes and the gravity key in hover tips,
// the trace's note in a Fold, the counts computed from the snapshot, two notes held to the measure
import { Tip } from "@/components/tool/ToolPage";
import { Fold } from "@/components/look";

// session 180: the map is loaded when it is first shown, so the network's own load is what it was
const NetworkMap = dynamic(() => import("./NetworkMap").then((m) => m.NetworkMap), { ssr: false });
const NetworkGravity = dynamic(() => import("./NetworkGravity").then((m) => m.NetworkGravity), { ssr: false });
const never = () => () => {};

export type NetNode = { id: string; name: string; iso: string | null; demand_mw: number | null; demand_ts: string | null;
  intensity: number | null; intensity_ts: string | null; volume_mwh: number; x: number; y: number; z: number;
  // session 54: set by the hourly refresh (warehouse/derived/network_hourly.py) on the seven ISO BAs
  demand_src?: "hourly"; demand_recent?: Record<string, number> };
export type NetLink = { a: string; b: string; mw: (number | null)[];
  /** session 8601: the frames read from the second side's report, when the file marks them (lib/networkMap.ts reportedBy); no file does yet */
  other?: number[] };
export type Snapshot = { built: string; window: [string, string]; hours: string[]; rule: string; nodes: NetNode[]; links: NetLink[];
  // session 54: the hourly snapshot's newest complete hour and the daily build it was merged onto
  newest_hour?: string; refresh?: "hourly"; base_built?: string };
/** Session 68: a historical story (warehouse/derived/network_stories.py). */
export type Story = { event: string; title: string; focus: string; tz: string; window: [string, string]; hours: string[]; built: string; rule: string;
  links: NetLink[]; demand: Record<string, (number | null)[]>; intensity: Record<string, Record<string, number>>; intensity_days: string[];
  /** session 13062 (row LA48): absent from the reviewer's form of the story (app/grid/story) */
  batteries?: Record<string, (number | null)[]>; hub_prices: Record<string, (number | null)[]>;
  missing: { link_hours: number; link_hours_from_other_side: number; demand_hours: number; left_out_bas: string[]; nodes_without_demand: string[]; batteries_reported?: string[] } };
/** Session 68: the live week's extras, read by the page from Supabase and aligned to the snapshot's hours. */
export type LiveExtras = { batteries: Record<string, (number | null)[]>; batterySource: Record<string, string>; prices: Record<string, (number | null)[]>;
  priceKind: Record<string, string>; demand: Record<string, (number | null)[]>;
  /** session 266: net generation of the seven ISO grids and US48 by hour of the week (eia930_all_generation), for the gravity shape */
  generation?: Record<string, (number | null)[]> };

const ET = new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", month: "short", day: "numeric", hour: "2-digit", minute: "2-digit", hourCycle: "h23" });
const fmt = (v: number) => (Math.round(v) === 0 ? 0 : Math.round(v)).toLocaleString("en-US");  // never "-0"
const GRID_SLUG: Record<string, string> = { CAISO: "caiso", ERCOT: "ercot", "ISO-NE": "isone", MISO: "miso", NYISO: "nyiso", PJM: "pjm", SPP: "spp" };
// the seven ISO balancing authorities' local time (the price board's operating days); the others' is not held
const LOCAL_TZ: Record<string, string> = { CISO: "America/Los_Angeles", ERCO: "America/Chicago", ISNE: "America/New_York", MISO: "Etc/GMT+5",
  NYIS: "America/New_York", PJM: "America/New_York", SWPP: "America/Chicago" };
// EIA's regional sums, which report interchange like balancing authorities but are not drawn
const EIA_REGIONS = new Set(["CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NW", "NY", "SE", "SW", "TEN", "TEX", "US48", "CAN", "MEX"]);
const BATTERY_PAGE: Record<string, string> = { ERCO: "ercot", CISO: "caiso" };
// chain 800, session 13062 (the laptop's audit row LA48): a story is read at /grid/story/<event> (app/grid/story), which
// leaves its batteries out for any browser but the internal view's (the proxy sends that one the file whole); the file
// itself, public/network/story_<event>.json, answers 404 to any other browser (proxy.ts HELD_FILES)
const STORIES: Record<string, { label: string; file: string }> = {
  uri_2021: { label: "Texas during Uri", file: "/grid/story/uri_2021" },
  east_heat_2025: { label: "The June 2025 heat", file: "/grid/story/east_heat_2025" },
};

/** Green (the lowest held) through fog (the middle of the held range) to cardinal (the highest) for carbon intensity,
 * kg CO2/MWh, over the held BAs' range; grey where not held. The fallbacks are the tokens' values, for a color asked
 * before readPalette has run. */
function colorOf(v: number | null, lo: number, hi: number): string {
  if (v === null) return PAL.none;
  const t = Math.max(0, Math.min(1, (v - lo) / (hi - lo || 1)));
  const low = rgbOf(PAL.low, [0x2e, 0x7d, 0x4f]), mid = rgbOf(PAL.mid, [0xf7, 0xf3, 0xea]), high = rgbOf(PAL.high, [0x8c, 0x15, 0x15]);
  const [a, b, u] = t < 0.5 ? [low, mid, t * 2] : [mid, high, (t - 0.5) * 2];
  return `rgb(${a.map((c, i) => Math.round(c + (b[i] - c) * u)).join(",")})`;
}
const localTime = (ts: string, tz: string) => new Intl.DateTimeFormat("en-US", { timeZone: tz, weekday: "short", month: "short", day: "numeric", hour: "2-digit", minute: "2-digit", hourCycle: "h23" }).format(new Date(ts));
const pct = (v: number) => v.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });

/** What the network draws: the live week or a story, the same nodes either way. */
type View = {
  kind: "live" | "story"; key: string; title: string; hours: string[]; links: NetLink[];
  /** session 93: a frame is a day (the replay), not an hour; hoursOf gives a frame's hours, for MWh */
  frame?: "day"; hoursOf?: (h: number) => number;
  /** session 124 (the replay): how many pairs hold a flow on each day, and the year's usual count */
  pairsHeld?: number[]; pairsUsual?: number;
  intensity: (id: string, h: number) => number | null; demand: (id: string, h: number) => number | null;
  battery: (id: string, h: number) => number | null; batteryReported: (id: string) => boolean; batterySource: (id: string) => string;
  price: (id: string, h: number) => number | null; priceKind: (id: string) => string; note?: string;
  /** chain 800, hostile read G5, Samuel's word of 4 December 2026: the note's words on batteries, drawn after it for everyone but a reviewer */
  batteryNote?: string;
};

/** Session 124 (v3 only): a hub price a new page does not show (MISO, paused) reads as not held; without v3 the price is the view's own. */
const priceOf = (view: View, v3on: boolean, id: string, h: number) => (v3on && PAUSED_PRICE[id] ? null : view.price(id, h));
// session 11000: a price held for a license (NYISO, ISO-NE) is no price to this page in any view, whatever the view's
// file carries. Each view's own `price` answers through this, so a held grid has no ring, no figure, and no part in
// the heaviest ring or in the period's range, on this page's version and on any other.
const unheld = (id: string, v: number | null | undefined): number | null => (HELD_PRICE[id] ? null : v ?? null);
// session 14000 (review page question 16, its default): the share line of the panel in a reviewer's view, where a held
// grid's node has no operator and so reaches the words for a grid whose demand is not held
export const REVIEWER_SHARE_WORDS = "Not held: a share needs the grid's demand, which this view gives for ERCOT, CAISO and SPP only";

/** Session 237: the canvas takes its colors from the token file (app/tokens.css), read where the canvas stands, so a
 * page under the brand draws the brand's. A canvas cannot read a CSS variable itself, so readPalette puts the tokens'
 * values here before a scene is built. Session 241: until then each entry is the token itself (the map, an SVG, reads
 * a var() as it stands); no color is written in this file. */
type Palette = { ink: string; ground: string; muted: string; accent: string; rule: string; low: string; mid: string; high: string; none: string };
const TOKENS: Record<keyof Palette, string> = { ink: "--color-ink", ground: "--color-panel", muted: "--color-muted", accent: "--color-accent", rule: "--color-rule",
  low: "--color-intensity-low", mid: "--color-intensity-mid", high: "--color-intensity-high", none: "--color-not-held" };
let PAL: Palette = Object.fromEntries((Object.keys(TOKENS) as (keyof Palette)[]).map((k) => [k, `var(${TOKENS[k]})`])) as Palette;
function readPalette(el: Element | null) {
  if (!el || typeof window === "undefined") return;
  const css = window.getComputedStyle(el);
  const next = { ...PAL };
  for (const k of Object.keys(TOKENS) as (keyof Palette)[]) { const v = css.getPropertyValue(TOKENS[k]).trim(); if (v) next[k] = v; }
  PAL = next;
}
/** A six-digit hex color as its three numbers; the fallback when the token is not one. */
function rgbOf(hex: string, fallback: number[]): number[] {
  const m = /^#([0-9a-f]{6})$/i.exec(hex);
  return m ? [0, 2, 4].map((i) => parseInt(m[1].slice(i, i + 2), 16)) : fallback;
}

export function Network({ snap, supply, live, v3, page }: { snap: Snapshot; supply: Record<string, Supply>; live: LiveExtras; v3?: { index: DailyIndex; complete?: Complete };
  /** session 237: the component is a view of the Grid tool (/grid). `keep` is the page's own query, which stays at the
   *  head of the address; the component's "view" and "grid" are written as "net" and "node" after it (lib/gridtool.ts).
   *  `node`: the balancing authority whose panel opens when the address names none (the grid chosen on the page). */
  page?: { keep: string; node: string | null; /** session 299: the shape the page's tab is (the Gravity tab), when the address says nothing */ shape?: Shape } }) {
  // session 8602: each balancing authority's EIA region, when the whole country's index is on the server (components/grid/BaRegions.tsx); without it the panel and the map's hover are as they were
  const baRegions = useBaRegions();
  const ownSearch = useCallback((search: string) => (page ? netFromPage(search, page.node) : search), [page]);
  const box = useRef<HTMLDivElement>(null);
  const graph = useRef<any>(null); // eslint-disable-line @typescript-eslint/no-explicit-any
  const three = useRef<any>(null); // eslint-disable-line @typescript-eslint/no-explicit-any
  const liveView: View = useMemo(() => ({
    // chain 800, hostile read G8, Samuel's word of 4 December 2026: the week's newest hour is a day and a half old or more
    // (EIA-930 publishes interchange about two days late), so it is named the latest week held, not live; its age is
    // stated under the chart, computed from the snapshot (components/grid/NetworkView.tsx)
    kind: "live", key: "live", title: "The latest week held", hours: snap.hours, links: snap.links,
    intensity: (id) => snap.nodes.find((n) => n.id === id)?.intensity ?? null,
    demand: (id, h) => {
      const n = snap.nodes.find((x) => x.id === id);
      const ts = snap.hours[h];
      if (!n) return null;
      const d = live.demand[id]?.[h];
      if (d !== null && d !== undefined) return d;  // the seven ISOs' hourly demand of the week (eia930_all_demand)
      if (n.demand_recent && ts in n.demand_recent) return n.demand_recent[ts];
      return n.demand_ts === ts ? n.demand_mw : null;
    },
    battery: (id, h) => live.batteries[id]?.[h] ?? null, batteryReported: (id) => !!live.batteries[id], batterySource: (id) => live.batterySource[id] ?? "",
    price: (id, h) => unheld(id, live.prices[id]?.[h]), priceKind: (id) => live.priceKind[id] ?? "",
  }), [snap, live]);
  const [view, setView] = useState<View>(liveView);
  const [range, setRange] = useState<[number, number]>([0, snap.hours.length]);
  // session 124 (v3 only): the live week opens on the newest hour every reporting pair holds; without v3, on the newest hour as before
  const openHour = v3?.complete && v3.complete.index >= 0 ? v3.complete.index : snap.hours.length - 1;
  const [hour, setHour] = useState(openHour);
  const [playing, setPlaying] = useState(false);
  const [pick, setPick] = useState<NetNode | null>(null);
  const [batteriesSwitch, setBatteriesOn] = useState(false);
  // session 12203 (chain 800, part C 5; Samuel's ruling of 4 December 2026, batteries are out): a reviewer sees no
  // battery switch, no battery story and no battery link, and no ring even from a shared address that asks for one
  const internal = useInternal();
  const reviewer = useReviewer() && !internal;
  const batteriesOn = batteriesSwitch && !reviewer;
  // session 8013 (chain 505, part E3): the map's areas colored by price instead of carbon, a choice the reader makes (carbon opens)
  const [mapPrice, setMapPrice] = useState(false);
  const [priceMeasure, setPriceMeasure] = useState<PriceMeasure>("day_avg");
  const pricesFile = usePricesMap(mapPrice && !!baRegions);
  const pricedMap = mapPrice && baRegions && pricesFile && pricesFile !== "none" ? pricesFile : null;
  const pricedRange = pricedMap ? mapPriceRange(pricedMap, priceMeasure) : null;
  const [noGl, setNoGl] = useState(false);
  const [loading, setLoading] = useState<string | null>(null);
  const [failed, setFailed] = useState<string | null>(null);
  const stories = useRef<Record<string, Story>>({});
  // session 93 (v3 only)
  const [pricesOn, setPricesOn] = useState(false);
  const [traceOn, setTraceOn] = useState(false);
  const [restored, setRestored] = useState(!v3);
  const [tracePeriod, setTracePeriod] = useState<"day" | "month" | "view">("month");  // session 124: in the replay, what the trace covers
  const dayAsk = useRef(0);  // session 124: the newest day asked for; an older year's file that arrives late is not shown over it
  const years = useRef<Record<string, Daily>>({});
  const isDayView = view.frame === "day";
  // session 180 (v3 only): the page's shape. The address's until the reader chooses one; the network when it says nothing
  const search = useSyncExternalStore(never, () => window.location.search, () => "");
  const [ownShape, setOwnShape] = useState<Shape | null>(page?.shape ?? null);   // session 299: the Gravity tab opens in its shape
  const shape: Shape = v3 ? ownShape ?? parseShape(search) : "network";
  const toggled = useRef(false);   // the reader has changed the shape: a network built after that is brought to the moment shown
  const [graphAt, setGraphAt] = useState(0);

  const held = useMemo(() => {
    const vals: number[] = [];
    for (const n of snap.nodes) for (let h = range[0]; h < range[1]; h += 24) { const v = view.intensity(n.id, h); if (v !== null) vals.push(v); }
    return vals.length ? vals : [0, 1];
  }, [view, range, snap.nodes]);
  const lo = Math.min(...held), hi = Math.max(...held);
  const ciTs = snap.nodes.map((n) => n.intensity_ts ?? "").reduce((a, b) => (b > a ? b : a), "");
  const maxDemand = Math.max(...snap.nodes.map((n) => n.demand_mw ?? 0)), maxVol = Math.max(...snap.nodes.map((n) => n.volume_mwh));
  const maxMw = Math.max(1, ...view.links.flatMap((l) => l.mw.map((v) => Math.abs(v ?? 0))));
  // session 68: a little smaller than before, so the ties between the spheres can be followed
  const size = (n: NetNode) => (n.demand_mw !== null ? 3 + 22 * Math.sqrt(n.demand_mw / maxDemand) : 2 + 10 * Math.sqrt(n.volume_mwh / maxVol));
  const batteryMax = useMemo(() => {
    const out: Record<string, number> = {};
    for (const n of snap.nodes) {
      let m = 0;
      for (let h = range[0]; h < range[1]; h++) { const v = view.battery(n.id, h); if (v !== null) m = Math.max(m, Math.abs(v)); }
      if (m > 0) out[n.id] = m;
    }
    return out;
  }, [view, range, snap.nodes]);

  // session 93: the highest hub price of the period shown, the scale of the price ring
  const priceMax = useMemo(() => {
    let m = 0;
    if (pricesOn) for (const n of snap.nodes) for (let h = range[0]; h < range[1]; h++) { const v = priceOf(view, !!v3, n.id, h); if (v !== null && v > m) m = v; }
    return m;
  }, [view, range, snap.nodes, pricesOn]);

  const linksAt = useCallback((h: number) => view.links.filter((l) => l.mw[h] !== null && l.mw[h] !== undefined && l.mw[h] !== 0).map((l) => {
    const v = l.mw[h] as number;
    return { source: v > 0 ? l.a : l.b, target: v > 0 ? l.b : l.a, mw: Math.abs(v), a: l.a, b: l.b };
  }), [view]);

  // session 30060 (the launch audit's line on the network: "No dot is named"): the seven ISOs' names stand above their
  // spheres at one size on the screen, 13 px at any zoom, a white edge round each letter; a name is drawn once and kept
  const nameSprite = (text: string, r: number, dim: boolean) => {
    const THREE = three.current, px = 13, k = 3, pad = 4;   // k: drawn three times larger, so it is sharp on a phone's screen
    const c = document.createElement("canvas"), x = c.getContext("2d");
    if (!x) return null;
    const font = `600 ${px * k}px ${window.getComputedStyle(document.body).fontFamily}`;
    x.font = font;
    c.width = Math.ceil(x.measureText(text).width) + 2 * pad * k; c.height = (px + 2 * pad) * k;
    x.font = font; x.textAlign = "center"; x.textBaseline = "middle"; x.lineJoin = "round";
    x.strokeStyle = PAL.ground; x.lineWidth = 4 * k; x.strokeText(text, c.width / 2, c.height / 2);
    x.fillStyle = PAL.ink; x.fillText(text, c.width / 2, c.height / 2);
    const map = new THREE.CanvasTexture(c);
    map.colorSpace = THREE.SRGBColorSpace; map.premultiplyAlpha = true;   // no grey fringe at the letters' white edge
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map, sizeAttenuation: false, depthTest: false, transparent: true, premultipliedAlpha: true, opacity: dim ? 0.35 : 1 }));
    // the height of the frame in the units of a sprite that keeps its size: twice the tangent of half the camera's angle
    const cam = graph.current?.camera() as { fov?: number } | undefined;
    const unit = (2 * Math.tan(((cam?.fov ?? 50) * Math.PI) / 360)) / Math.max(1, box.current?.clientHeight ?? 600);
    s.scale.set((c.width / k) * unit, (c.height / k) * unit, 1);
    const under = text === "NYISO";   // between ISO-NE and PJM: under its sphere, or a phone draws the three names over one another
    s.center.set(0.5, under ? 1 : 0);
    s.position.set(0, under ? -r : r, 0);
    s.renderOrder = 10;
    s.raycast = () => {};   // a click on a name goes to what is under it
    s.userData.gridName = text;
    return s;
  };

  // the node's own object: the same sphere 3d-force-graph draws (radius cube root of the value times 4), with its own
  // opacity so the rest can be dimmed without changing a color, and the battery ring when the switch is on
  const nodeObject = useCallback((n: NetNode) => {
    const THREE = three.current;
    const g = new THREE.Group();
    const r = Math.cbrt(size(n)) * 4;
    const dim = pick !== null && pick.id !== n.id && !view.links.some((l) => (l.a === pick.id && l.b === n.id) || (l.b === pick.id && l.a === n.id));
    const mat = new THREE.MeshLambertMaterial({ color: colorOf(view.intensity(n.id, hour), lo, hi), transparent: true, opacity: dim ? 0.22 : 0.95 });
    g.add(new THREE.Mesh(new THREE.SphereGeometry(r, 16, 12), mat));
    const label = GRAVITY_GRIDS.find((x) => x.id === n.id)?.label;   // the names the gravity shape draws, the same for every reader
    const name = label ? nameSprite(label, r, dim) : null;
    if (name) g.add(name);
    const mw = batteriesOn ? view.battery(n.id, hour) : null;
    if (batteriesOn && mw !== null && batteryMax[n.id]) {
      const f = Math.max(0.02, Math.min(1, 0.5 + 0.5 * (mw / batteryMax[n.id])));  // full: discharging at its most; empty: charging
      const pts = [];
      for (let k = 0; k <= 64 * f; k++) { const t = Math.PI / 2 - (2 * Math.PI * k) / 64; pts.push(new THREE.Vector3(Math.cos(t) * r * 1.45, Math.sin(t) * r * 1.45, 0)); }
      const ring = new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineBasicMaterial({ color: PAL.ink, transparent: true, opacity: dim ? 0.25 : 0.85 }));
      ring.onBeforeRender = (_r: unknown, _s: unknown, camera: { quaternion: unknown }) => { ring.quaternion.copy(camera.quaternion); };
      g.add(ring);
    }
    // session 93: the price ring, outside the batteries' ring: a full circle whose weight follows the hub price
    const w = pricesOn && n.id !== "PJM" ? priceWeight(priceOf(view, !!v3, n.id, hour), priceMax) : null;
    if (w !== null) {
      const torus = new THREE.Mesh(new THREE.TorusGeometry(r * 1.8, r * (0.015 + 0.11 * w), 6, 48), new THREE.MeshBasicMaterial({ color: PAL.ink, transparent: true, opacity: dim ? 0.2 : 0.7 }));
      torus.userData.priceRing = true;
      torus.onBeforeRender = (_r: unknown, _s: unknown, camera: { quaternion: unknown }) => { torus.quaternion.copy(camera.quaternion); };
      g.add(torus);
    }
    return g;
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [view, hour, lo, hi, pick, batteriesOn, batteryMax, pricesOn, priceMax]);

  useEffect(() => {
    let alive = true;
    const el = box.current;
    // session 180: no scene, and nothing loaded for one, while the map is the shape shown
    readPalette(box.current);
    if (shape !== "network" || (v3 && (ownShape ?? parseShape(window.location.search)) !== "network")) return;
    if (!el) return;
    const fail = () => { queueMicrotask(() => setNoGl(true)); };  // not synchronously inside the effect
    try {
      const c = document.createElement("canvas");
      if (!(c.getContext("webgl2") || c.getContext("webgl"))) { fail(); return; }
    } catch { fail(); return; }
    // session 428 (session 411's item for 401): the scene's chunk (3d-force-graph with three.js, 841 KB) is fetched once
    // its frame is on screen or within 200 px of it, not while a phone opens on the words and controls above the frame
    const load = () => Promise.all([import("3d-force-graph"), import("three")]).then(([{ default: ForceGraph3D }, THREE]) => {
      if (!alive || !el) return;
      three.current = THREE;
      const nodes = snap.nodes.map((n) => ({ ...n, fx: n.x, fy: n.y, fz: n.z }));
      const g = new ForceGraph3D(el, { controlType: "orbit" })
        .showNavInfo(false)  // session 30053: its line of mouse buttons ("Right-click: pan") stood on phones too; the words under the picture say how it moves
        .width(el.clientWidth).height(el.clientHeight).backgroundColor(PAL.ground)
        .graphData({ nodes, links: linksAt(snap.hours.length - 1) })
        .nodeId("id").nodeLabel((n: object) => (n as NetNode).name)
        .nodeVal((n: object) => size(n as NetNode)).nodeThreeObject((n: object) => nodeObject(n as NetNode))
        .linkColor(() => PAL.muted).linkOpacity(0.45)
        .linkWidth((l: object) => 0.4 + 3 * Math.sqrt((l as { mw: number }).mw / maxMw))
        .linkDirectionalParticles((l: object) => ((l as { mw: number }).mw > 0 ? 2 : 0))
        .linkDirectionalParticleSpeed((l: object) => 0.002 + 0.02 * ((l as { mw: number }).mw / maxMw))
        .linkDirectionalParticleWidth(1.6).linkDirectionalParticleColor(() => PAL.accent)
        .cooldownTicks(0).enableNodeDrag(false)
        .onNodeClick((n: object) => setPick(snap.nodes.find((x) => x.id === (n as NetNode).id) ?? null));
      const ctl = g.controls() as { autoRotate: boolean; autoRotateSpeed: number; addEventListener: (e: string, f: () => void) => void };
      ctl.autoRotate = true;
      ctl.autoRotateSpeed = 0.6;
      ctl.addEventListener("start", () => { ctl.autoRotate = false; }); // stops when touched
      g.cameraPosition({ x: 0, y: 0, z: 700 });
      graph.current = g;
      // session 93 (v3 only): the browser check counts the rings in the scene itself, through the frame's element
      if (v3) (el as unknown as { __erwGraph?: unknown }).__erwGraph = g;
      // session 68: the network fills its frame when the page opens
      setTimeout(() => { if (alive) g.zoomToFit(0, 10); }, 300);
      setTimeout(() => { if (alive) g.zoomToFit(400, 10); }, 1200);
      // session 180: back from the map, the scene takes the hour, view and selection shown.
      // session 8604 (the reader's read, row 17): and so it does when the page opens. The scene is built on the week's
      // newest hour (above), but since session 124 the page opens on the newest hour every reporting pair holds, which is
      // usually earlier: until the slider was moved the scene drew the newest hour's ties under a line and a slider that
      // named another hour (139 ties drawn for an hour whose own count is 148, on production on 19 November 2026).
      setGraphAt((k) => k + 1);
    }).catch(() => setNoGl(true));
    let seen: IntersectionObserver | null = null;
    if (typeof IntersectionObserver === "undefined") load();
    else {
      seen = new IntersectionObserver((es) => { if (es.some((e) => e.isIntersecting)) { seen?.disconnect(); seen = null; load(); } }, { rootMargin: "200px 0px" });
      seen.observe(el);
    }
    const onResize = () => { if (graph.current && el) graph.current.width(el.clientWidth).height(el.clientHeight); };
    window.addEventListener("resize", onResize);
    return () => { alive = false; seen?.disconnect(); window.removeEventListener("resize", onResize); graph.current?._destructor?.(); graph.current = null; };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [shape]);

  // each hour, view, selection or switch: the links and the nodes' objects again
  useEffect(() => {
    const g = graph.current;
    if (!g) return;
    const { nodes } = g.graphData();
    g.graphData({ nodes, links: linksAt(hour) });
    g.nodeThreeObject((n: object) => nodeObject(n as NetNode));
    g.linkOpacity(pick ? 0.6 : 0.45)
      .linkColor((l: object) => { const x = l as { a: string; b: string }; return pick && x.a !== pick.id && x.b !== pick.id ? PAL.rule : PAL.muted; })
      .linkDirectionalParticles((l: object) => { const x = l as { a: string; b: string; mw: number }; return pick && x.a !== pick.id && x.b !== pick.id ? 0 : (x.mw > 0 ? 2 : 0); });
  }, [hour, view, pick, batteriesOn, pricesOn, linksAt, nodeObject, graphAt]);

  // the panel opening or closing changes the frame's width: the canvas follows it
  useEffect(() => {
    const t = setTimeout(() => { const el = box.current; if (graph.current && el) graph.current.width(el.clientWidth).height(el.clientHeight); }, 0);
    return () => clearTimeout(t);
  }, [pick]);

  useEffect(() => {
    if (!playing) return;
    const t = setInterval(() => setHour((h) => (h + 1 >= range[1] || h < range[0] ? range[0] : h + 1)), isDayView ? 180 : 700);  // a year plays in about a minute
    return () => clearInterval(t);
  }, [playing, range, isDayView]);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => { if (e.key === "Escape") setPick(null); };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, []);

  const focusOn = (id: string | null) => {
    const g = graph.current;
    if (!g) return;
    if (!id) { g.zoomToFit(1200, 20); return; }
    const n = snap.nodes.find((x) => x.id === id);
    if (!n) return;
    const d = Math.hypot(n.x, n.y, n.z) || 1, k = 1 + 260 / d;
    (g.controls() as { autoRotate: boolean }).autoRotate = false;
    g.cameraPosition({ x: n.x * k, y: n.y * k, z: n.z * k + 60 }, { x: n.x, y: n.y, z: n.z }, 1500);
  };

  const watchLive = (play = true) => {
    setFailed(null); setView(liveView); setRange([0, snap.hours.length]); setHour(openHour); setPick(null); focusOn(null); setPlaying(play);
  };
  const watchEvening = (play = true) => {
    // the newest Pacific day whose every hour is in the live week
    // session 8604: and for which California's batteries are reported (lib/networkV3.ts eveningDay): the batteries'
    // table can end a day or two before the week's interchange, and the story then drew no battery at all. A newer
    // whole day with no report is passed over and named in the line under the controls.
    const e = eveningDay(snap.hours, live.batteries.CISO);
    if (e) {
      const { day: d, idx } = e;
      const passed = e.passed.length ? `The batteries are not reported yet for ${e.passed.slice().reverse().join(" and ")} (Pacific), the newest whole day${e.passed.length > 1 ? "s" : ""} of the week: this is the newest day that holds them.` : undefined;
      setFailed(null); setView({ ...liveView, key: "evening", title: `California's evening, ${d} (Pacific)`, batteryNote: passed }); setRange([idx[0], idx.at(-1)! + 1]); setHour(idx[0]);
      setBatteriesOn(true); setPick(snap.nodes.find((n) => n.id === "CISO") ?? null); focusOn("CISO"); setPlaying(play);
      return idx;
    }
    setFailed("The live week holds no complete Pacific day.");
    return null;
  };
  const watchStory = async (event: string, play = true) => {
    setPlaying(false); setFailed(null);
    let s = stories.current[event];
    if (!s) {
      setLoading(event);
      try {
        const r = await fetch(STORIES[event].file);
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        s = (await r.json()) as Story;
        stories.current[event] = s;
      } catch (e) {
        setLoading(null); setFailed(`${STORIES[event].label} could not be loaded (${(e as Error).message}).`);
        return null;
      }
      setLoading(null);
    }
    const dayOf = (ts: string) => new Intl.DateTimeFormat("en-CA", { timeZone: s.tz }).format(new Date(ts));
    const v: View = {
      kind: "story", key: event, title: `${s.title}, ${s.window[0]} to ${s.window[1]}`, hours: s.hours, links: s.links,
      intensity: (id, h) => s.intensity[id]?.[dayOf(s.hours[h])] ?? null,
      demand: (id, h) => s.demand[id]?.[h] ?? null,
      battery: (id, h) => s.batteries?.[id]?.[h] ?? null, batteryReported: (id) => !!s.batteries?.[id], batterySource: () => "EIA-930",
      price: (id, h) => unheld(id, s.hub_prices[id]?.[h]), priceKind: () => "real time",
      note: `${s.missing.link_hours.toLocaleString("en-US")} pair-hours not reported by either side (left blank); ${s.missing.link_hours_from_other_side.toLocaleString("en-US")} read from the other side's report; ${s.missing.demand_hours.toLocaleString("en-US")} hours of demand not reported. Not drawn (no place in today's network): ${s.missing.left_out_bas.filter((b) => !EIA_REGIONS.has(b)).join(", ") || "none"}.${tieStoryNote(event, s.window)}`,  // chain 1010 (ECO-12): the two reports of one tie
      batteryNote: `Batteries reported for this period: ${s.missing.batteries_reported?.length ? s.missing.batteries_reported.join(", ") : "none"}.`,
    };
    setView(v); setRange([0, s.hours.length]); setHour(0); setPick(snap.nodes.find((n) => n.id === s.focus) ?? null); focusOn(s.focus); setPlaying(play);
    return s;
  };
  // session 93: the replay. A day since 2019, from its year's file; the frames are the year's days, so "Play the year"
  // runs from the day shown to the year's last day held, and round again.
  const watchDay = async (day: string, play = false) => {
    if (!v3) return null;
    const d = clampDay(day, v3.index);
    if (!d) { setFailed(`${day} is not a date.`); return null; }
    setPlaying(false); setFailed(null);
    const y = d.slice(0, 4);
    const ask = (dayAsk.current += 1);
    let f = years.current[y];
    if (!f) {
      setLoading("day");
      try {
        const r = await fetch(v3.index.years[y].file);
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        f = (await r.json()) as Daily;
        years.current[y] = f;
      } catch (e) {
        setLoading(null); setFailed(`The days of ${y} could not be loaded (${(e as Error).message}).`);
        return null;
      }
      setLoading(null);
    }
    if (ask !== dayAsk.current) return f;  // a later day was asked for while this year's file was on its way
    const hrs = f.days.map(easternHours);
    const v: View = {
      kind: "story", key: "day", frame: "day", hoursOf: (h) => hrs[h] ?? 24, title: `The days of ${y}, from EIA's daily interchange`, hours: f.days.map(dayFrame), links: f.links,
      pairsHeld: f.pairs_held, pairsUsual: f.pairs_usual,
      intensity: (id, h) => f.intensity[id]?.[h] ?? null, demand: (id, h) => f.demand?.[id]?.[h] ?? null,   // session 109: EIA's daily demand, the day's average MW
      battery: () => null, batteryReported: () => false, batterySource: () => "",
      price: (id, h) => unheld(id, f.hub_prices[id]?.[h]), priceKind: () => "real time, the mean of the day's hours",
      note: `Each day is EIA's Eastern day; a flow is the day's MWh over its hours, the day's average MW. ${f.missing.pair_days.toLocaleString("en-US")} pair-days of ${y} not reported by either side (left blank); ${f.missing.pair_days_screened.toLocaleString("en-US")} screened out as days no tie can carry (the monthly supply table's rule); ${f.missing.pair_days_from_other_side.toLocaleString("en-US")} read from the other side's report.${f.demand ? "" : " Demand is not held by day."} Not drawn (no place in today's network): ${v3.index.left_out_bas.join(", ") || "none"}.`,
      batteryNote: "Batteries are not held by day.",
    };
    const i = Math.max(0, f.days.indexOf(d));
    setView(v); setRange([0, f.days.length]); setHour(i); setPlaying(play);
    return f;
  };

  const ts = view.hours[Math.min(hour, view.hours.length - 1)];
  const unit = isDayView ? "day" : "hour";
  const hoursOf = view.hoursOf ?? (() => 1);
  const nameOf = (id: string) => snap.nodes.find((n) => n.id === id)?.name ?? id;
  const ties = useMemo(() => (pick ? view.links.filter((l) => l.a === pick.id || l.b === pick.id).map((l) => {
    const v = l.mw[hour];
    if (v === null || v === undefined) return null;
    return { other: l.a === pick.id ? l.b : l.a, imp: l.a === pick.id ? -v : v };  // positive: the neighbour supplies this grid
  }).filter((x): x is { other: string; imp: number } => !!x).sort((x, y) => y.imp - x.imp) : []), [pick, hour, view]);
  const netImport = ties.reduce((a, t) => a + t.imp, 0);
  // session 93: trace the power over the period shown (the frames of the range), two steps
  // session 124: in the replay the trace covers the day shown, its month (as it opens) or the whole year; elsewhere, the view
  const traceSpan: [number, number] = isDayView ? (tracePeriod === "day" ? [hour, hour + 1] : tracePeriod === "month" ? monthSpan(view.hours, hour) : range) : range;
  const traced = useMemo(() => (v3 && traceOn && pick ? tracePower(view.links, traceSpan[0], traceSpan[1], pick.id, hoursOf) : null),
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [v3, traceOn, pick, view, traceSpan[0], traceSpan[1]]);
  const thin = isDayView && view.pairsHeld && view.pairsUsual ? { held: view.pairsHeld[hour] ?? 0, usual: view.pairsUsual } : null;
  const priceRange = useMemo(() => {
    if (!v3 || !pricesOn || !pick) return null;
    const vals: number[] = [];
    for (let h = range[0]; h < range[1]; h++) { const v = priceOf(view, !!v3, pick.id, h); if (v !== null) vals.push(v); }
    return vals.length ? { lo: Math.min(...vals), hi: Math.max(...vals), n: vals.length } : null;
  }, [v3, pricesOn, pick, view, range]);
  const priceRings = pricesOn ? snap.nodes.filter((n) => n.id !== "PJM" && priceOf(view, !!v3, n.id, hour) !== null).length : 0;

  // session 93: the address holds the view. Once, when the page opens, the view the address names is restored (never
  // playing: a shared link shows a moment); from then on every change is written to the address, without a navigation.
  useEffect(() => {
    if (!v3) return;
    let alive = true;
    (async () => {
      const want = parseShared(ownSearch(window.location.search));
      let frames: string[] = snap.hours;
      if (want.view === "day" && want.t) { const f = await watchDay(want.t, false); frames = f ? f.days.map(dayFrame) : frames; }
      else if (want.view === "uri_2021" || want.view === "east_heat_2025") { const s = await watchStory(want.view, false); frames = s ? s.hours : frames; }
      else if (want.view === "evening") { watchEvening(false); }
      else if (want.t || want.grid || want.batteries || want.prices || want.trace) { watchLive(false); }
      if (!alive) return;
      if (want.t && want.view !== "day") { const i = frames.indexOf(want.t); if (i >= 0) setHour(i); else setFailed(`The hour ${want.t.slice(0, 13).replace("T", " ")}:00 UTC of the link is no longer in this view; the newest is shown.`); }
      if (want.grid) { const n = snap.nodes.find((x) => x.id === want.grid) ?? null; setPick(n); if (n) setTimeout(() => focusOn(n.id), 1600); }
      else if (want.view === "day") setPick(null);
      if (want.batteries) setBatteriesOn(true);
      if (want.prices) setPricesOn(true);
      if (want.trace) setTraceOn(true);
      setRestored(true);
    })();
    return () => { alive = false; };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);
  const shared = v3 ? sharedQuery({ view: view.key as ViewKey, t: view.key === "live" && hour === openHour ? null : (isDayView ? ts.slice(0, 10) : ts),
    // chain 800, session 14100 (audit F5; Samuel's rule of 6 December 2026): a reviewer's pick of a held grid (PJM, MISO, NYIS,
    // ISNE) is not written into the address, which the proxy would answer with the in-review page on a reload or a copy
    grid: pick && !(reviewer && heldWord(pick.id)) ? pick.id : null, batteries: batteriesOn, prices: pricesOn, trace: traceOn }) : "";
  useEffect(() => {
    if (!v3 || !restored || playing) return;  // while it plays the address would change five times a second
    window.history.replaceState(null, "", `${window.location.pathname}${page ? netToPage(page.keep, withShape(shared, shape)) : withShape(shared, shape)}`);
  }, [v3, restored, playing, shared, shape, page]);
  // session 180: what the map draws, from the same view, hour and selection as the network
  const mapFlows = useMemo(() => (shape === "map" ? linksAt(hour) : []), [shape, linksAt, hour]);
  const mapNeighbours = useMemo(() => new Set(pick && shape !== "network" ? view.links.filter((l) => l.a === pick.id || l.b === pick.id).map((l) => (l.a === pick.id ? l.b : l.a)) : []), [pick, view, shape]);
  // session 8601 (chain 504): what the map's hovers say and its batteries' ring draws, from the same view, frame and
  // switches as the panel. Read only while the map is the shape shown; the network's own drawing asks for none of it.
  const mapFrame: MapFrame | undefined = shape !== "map" ? undefined : { when: isDayView ? `${ts.slice(0, 10)}, EIA's Eastern day` : `${ts.slice(0, 13).replace("T", " ")}:00 UTC, ${ET.format(new Date(ts))} Eastern`,
    unit: isDayView ? "day" : "hour",
    tables: isDayView ? "eia930_daily_interchange, eia930_daily_demand, carbon_intensity_daily" : view.kind === "live" ? "eia930_all_interchange, eia930_all_demand, carbon_intensity_hourly" : "eia930_event_hourly_interchange, carbon_intensity_daily",
    // session 8604 (the reader's read, row 1): a tie's megawatts come from the interchange table alone
    flowTable: isDayView ? "eia930_daily_interchange" : view.kind === "live" ? "eia930_all_interchange" : "eia930_event_hourly_interchange" };
  const mapFigures = (id: string): MapFigures => {
    const c = view.intensity(id, hour);
    return { intensity: c, intensityShown: c === null ? undefined : view.kind === "live" ? shown(c) : String(fmt(c)), demand: view.demand(id, hour), ...netOf(view.links, id, hour), region: baRegions?.[id]?.name };
  };
  const mapBattery = (id: string) => (view.batteryReported(id) ? { mw: view.battery(id, hour), max: batteryMax[id] ?? 0 } : null);
  // session 8612 (the second read of the map, row 37): where the newest battery report of the view is, for the map to
  // say when the frame shown holds none. Read only while the map is shown with its batteries on.
  const mapBatteryNewest = useMemo(() => {
    if (shape !== "map" || !batteriesOn) return undefined;
    const at = newestBatteryFrame(view.hours.length, snap.nodes.map((n) => n.id).filter((id) => view.batteryReported(id)), view.battery);
    if (!at) return null;
    const t = view.hours[at.frame];
    return { when: view.frame === "day" ? t.slice(0, 10) : `${t.slice(0, 13).replace("T", " ")}:00 UTC`, grids: at.grids };
  }, [shape, batteriesOn, view, snap.nodes]);
  const mapSide = (a: string, b: string) => reportedBy(view.links.find((l) => l.a === a && l.b === b)?.other, hour);
  // session 266: what the gravity shape draws, from the same view, hour and ties as the panel
  const gravity = useMemo(() => {
    if (shape !== "gravity") return null;
    const gen: Record<string, number | null> = {}, net: Record<string, number | null> = {};
    for (const id of [...GRAVITY_GRIDS.map((g) => g.id), GRAVITY_CENTER]) gen[id] = view.kind === "live" ? live.generation?.[id]?.[hour] ?? null : null;
    for (const g of GRAVITY_GRIDS) net[g.id] = netImportAt(view.links, g.id, hour);
    return { gen, net, held: view.kind === "live" && !isDayView };
  }, [shape, view, hour, live, isDayView]);
  const choose = (to: Shape) => { if (to !== shape) { toggled.current = true; setOwnShape(to); } };
  const demandNow = pick ? view.demand(pick.id, hour) : null;
  const buttons = "border border-accent px-3 py-1 text-sm text-accent hover:bg-paper";
  // the live week's demand carries its check key: from the hourly refresh's snapshot in Storage, else eia930_all_demand
  const demandKey = (n: NetNode, t: string, v: number) => {
    if (view.kind !== "live") return fmt(v);
    const check = n.demand_src === "hourly" && n.demand_recent && t in n.demand_recent && n.demand_recent[t] === v
      ? `netsnap|${n.id}|demand_mw|${t}` : `series|eia930_all_demand|eia930:${n.id}|demand_mw|${t}`;
    return <Num check={check} raw={v}>{shown(v)}</Num>;
  };

  return (
    <div>
      {v3 ? (
        <div className="mb-3 flex items-center gap-1 text-sm" role="group" aria-label="Show as" data-shape-toggle={shape}>
          {(["map", "network", "gravity"] as const).map((k) => (
            <button key={k} type="button" onClick={() => choose(k)} aria-pressed={shape === k} data-shape={k}
              className={`border px-4 py-1.5 ${shape === k ? "border-ink bg-ink text-white" : "border-rule text-ink"}`}>{k === "map" ? "Map" : k === "network" ? "Network" : "Gravity"}</button>
          ))}
        </div>
      ) : null}
      <div className="mb-2 flex flex-wrap items-center gap-2 text-sm" role="group" aria-label="Watch">
        <span className="mr-1 text-muted">Watch:</span>
        <button type="button" onClick={() => watchLive()} className={buttons} aria-pressed={view.key === "live"}>Latest week held</button>
        {reviewer ? null : <button type="button" onClick={() => watchEvening()} className={buttons} aria-pressed={view.key === "evening"}>California&apos;s evening</button>}
        <button type="button" onClick={() => watchStory("uri_2021")} className={buttons} aria-pressed={view.key === "uri_2021"}>{loading === "uri_2021" ? "Loading..." : "Texas during Uri"}</button>
        <button type="button" onClick={() => watchStory("east_heat_2025")} className={buttons} aria-pressed={view.key === "east_heat_2025"}>{loading === "east_heat_2025" ? "Loading..." : "The June 2025 heat"}</button>
        {v3 ? (
          <span className="flex flex-wrap items-center gap-2" data-replay="1">
            <label className="ml-2 text-muted" htmlFor="replay-day">A day since {v3.index.first.slice(0, 4)}:</label>
            <input id="replay-day" type="date" min={v3.index.first} max={v3.index.last} value={isDayView ? ts.slice(0, 10) : ""} onChange={(e) => { if (e.target.value) void watchDay(e.target.value); }}
              className="border border-rule bg-panel px-2 py-0.5 text-sm" />
            <button type="button" onClick={() => { if (isDayView) setPlaying(true); else void watchDay(`${v3.index.last.slice(0, 4)}-01-01`, true); }} className={buttons} aria-pressed={isDayView && playing}>{loading === "day" ? "Loading..." : "Play the year"}</button>
          </span>
        ) : null}
      </div>
      <div className="mb-2 flex flex-wrap items-center gap-3 text-sm">
        <button type="button" onClick={() => setPlaying(!playing)} className="border border-accent px-3 py-1 text-accent">{playing ? "Pause" : "Play"}</button>
        <input type="range" min={range[0]} max={range[1] - 1} value={Math.min(Math.max(hour, range[0]), range[1] - 1)} onChange={(e) => { setPlaying(false); setHour(Number(e.target.value)); }}
          className="w-64" aria-label={isDayView ? "Day shown" : "Hour shown"} />
        <span className="tabular-nums">{isDayView ? <>{ts.slice(0, 10)}, EIA&apos;s Eastern day (the day&apos;s average MW)</> : <>{ts.slice(0, 13).replace("T", " ")}:00 UTC, {ET.format(new Date(ts))} Eastern</>}</span>
        {reviewer ? null : <button type="button" role="switch" aria-checked={batteriesOn} onClick={() => setBatteriesOn(!batteriesOn)}
          className={`ml-auto border px-3 py-1 ${batteriesOn ? "border-ink bg-ink text-white" : "border-rule text-ink"}`}>Batteries: {batteriesOn ? "on" : "off"}</button>}
        {v3 ? (
          <button type="button" role="switch" aria-checked={pricesOn} onClick={() => setPricesOn(!pricesOn)}
            className={`border px-3 py-1 ${pricesOn ? "border-ink bg-ink text-white" : "border-rule text-ink"}`}>Prices: {pricesOn ? "on" : "off"}</button>
        ) : null}
      </div>
      <div className="mb-1 text-xs text-muted" data-network-view={view.key} {...(v3 ? { "data-frame": unit, "data-t": isDayView ? ts.slice(0, 10) : ts, "data-playing": playing ? "1" : "0",
        "data-price-rings": String(priceRings), "data-frames": String(range[1] - range[0]), "data-restored": restored ? "1" : "0" } : {})}>
        Showing: {view.title}.{failed ? <span className="text-accent"> {failed}</span> : null}{view.note || (view.batteryNote && !reviewer) || (v3 && view.key === "live" && v3.complete) ? <Tip label="the hour shown" id="net-showing">{view.note ? <>{view.note}</> : null}{view.batteryNote && !reviewer ? <> {view.batteryNote}</> : null}
        {v3 && view.key === "live" && v3.complete ? (
          <span className="mt-1 block" data-complete-hour={v3.complete.hour ?? "none"}>
            {v3.complete.hour ? <>The week opens on {v3.complete.hour.slice(0, 13).replace("T", " ")}:00 UTC, the newest hour that every one of the {v3.complete.reporting} reporting pairs holds.
              {v3.complete.newest !== v3.complete.hour ? <> Later hours, to {v3.complete.newest.slice(0, 13).replace("T", " ")}:00 UTC, are on the slider; the newest holds {v3.complete.newestPairs} of the {v3.complete.reporting}.</> : null}</>
              : <>No hour of the week holds every reporting pair; the newest hour is shown.</>}
            {v3.complete.silent.length ? <> Not reporting for two days or more: {v3.complete.silent.map((x) => `${x.a} with ${x.b}${x.last ? ` (last ${x.last.slice(0, 13).replace("T", " ")}:00 UTC)` : " (nothing this week)"}`).join("; ")}.</> : null}
          </span>
        ) : null}</Tip> : null}
        {thin && thin.held < 0.5 * thin.usual ? (
          <span className="block text-accent" data-thin-day={`${thin.held}/${thin.usual}`}>
            {thin.held === 0 ? <>EIA&apos;s file holds no flow for this day: nothing is drawn between the grids, and nothing stands in for it.</>
              : <>EIA&apos;s file holds {thin.held} of the usual {thin.usual} pairs for this day: what is not drawn was not reported.</>}
          </span>
        ) : null}
      </div>
      {/* session 30068 (row C990-56 of the launch audit): what a ball, its color and a line are, before the picture; the full key is under it */}
      {shape === "network" && !noGl ? (
        <p className="mb-2 max-w-3xl text-sm" data-network-key="1">Each ball is one balancing authority: larger where more power is used or traded, green where its power carries less CO2 and red where it carries more. A
          line is a trade between two, and the dots on it run from the one sending power to the one taking it.</p>
      ) : null}
      {/* session 8013 (chain 505, part E3): the map's areas by carbon (as it opens) or by price, in the Grid tool only */}
      {shape === "map" && baRegions ? <PriceControls on={mapPrice} setOn={setMapPrice} measure={priceMeasure} setMeasure={setPriceMeasure} m={pricesFile} /> : null}
      <div className={`grid grid-cols-[minmax(0,1fr)] gap-3 ${pick ? "lg:grid-cols-[minmax(0,1fr)_340px]" : ""}`}>
        {shape === "map" ? (
          <NetworkMap nodes={snap.nodes} flows={mapFlows} maxMw={maxMw} colorOf={pricedMap ? (id) => colorOf(priceValue(pricedMap, id, priceMeasure), pricedRange?.[0] ?? 0, pricedRange?.[1] ?? 1) : (id) => colorOf(view.intensity(id, hour), lo, hi)} priceOf={pricedMap ? (id) => priceLine(pricedMap, id, priceMeasure) : undefined} pick={pick?.id ?? null} neighbours={mapNeighbours}
            onPick={(id) => setPick(snap.nodes.find((n) => n.id === id) ?? null)}
            frame={mapFrame} figures={mapFigures} battery={batteriesOn ? mapBattery : undefined} batteryNewest={mapBatteryNewest} sideOf={mapSide} />
        ) : shape === "gravity" && gravity ? (
          <NetworkGravity gen={gravity.gen} net={gravity.net} held={gravity.held} names={new Map(snap.nodes.map((n) => [n.id, n.name]))} colorOf={(id) => colorOf(view.intensity(id, hour), lo, hi)}
            pick={pick?.id ?? null} neighbours={mapNeighbours} onPick={(id) => setPick(snap.nodes.find((n) => n.id === id) ?? null)} />
        ) : noGl ? (
          <p className="max-w-3xl border border-rule bg-panel p-4 text-sm">
            This browser cannot draw 3D (WebGL is not available), so the network is not shown. The table of balancing authorities below, and{" "}
            <Link href="/grid">grid conditions</Link>, hold the same numbers.
          </p>
        ) : (
          <div ref={box} className="w-full min-w-0 cursor-grab overflow-hidden border border-rule" style={{ height: "min(72vh, 620px)", minHeight: 420 }}
            aria-label="A 3D network of the US balancing authorities and their interchange; drag to rotate, scroll to zoom, click a grid for its panel" role="img" />
        )}
        {pick ? (
          <aside className="border border-rule bg-panel p-3 text-sm" aria-label={`${pick.name}, the ${unit} shown`} data-panel={pick.id}>
            <div className="mb-2 flex items-start justify-between gap-2">
              <div>
                <div className="font-serif text-lg text-accent">{pick.name}</div>
                <div className="font-mono text-xs text-muted">{pick.id}{pick.iso ? <> &middot; <Link href={`/grid?grid=${GRID_SLUG[pick.iso]}`}>{pick.iso}&apos;s grid page</Link></> : null}</div>
                {/* session 8602: the EIA region the authority is in, a link that opens the region in the tool */}
                {baRegions?.[pick.id] ? <div className="text-xs" data-panel-region={baRegions[pick.id].code}>EIA region: <Link href={`/grid?region=${baRegions[pick.id].code.toLowerCase()}`}>{baRegions[pick.id].name}</Link></div> : null}
              </div>
              <button type="button" onClick={() => setPick(null)} className="border border-rule px-2 py-0.5 text-xs" aria-label="Close the panel">Close</button>
            </div>
            <p className="mb-2 text-xs">{isDayView ? <>{ts.slice(0, 10)}, EIA&apos;s Eastern day</> : (LOCAL_TZ[pick.id] ?? baRegions?.[pick.id]?.tz) ? <>{localTime(ts, (LOCAL_TZ[pick.id] ?? baRegions?.[pick.id]?.tz) as string)} local time</> : <>{ts.slice(0, 13).replace("T", " ")}:00 UTC (its local time is not held)</>}</p>
            <dl className="space-y-1.5">
              <div>
                <dt className="text-xs text-muted">Net {netImport >= 0 ? "imports" : "exports"} this {unit}</dt>
                <dd>{ties.length ? <>{fmt(Math.abs(netImport))} MW{isDayView ? " on average" : ""}{demandNow ? <>, {pct((Math.abs(netImport) / demandNow) * 100)} percent of its {demandKey(pick, ts, demandNow)} MW demand</> : <> (its demand for this {unit} is not held)</>}</> : `no tie reported this ${unit}`}</dd>
              </div>
              <div>
                <dt className="text-xs text-muted">Who is supplying it, largest first</dt>
                <dd>{ties.length ? (
                  <ul className="mt-0.5 space-y-0.5 tabular-nums">
                    {ties.map((t) => <li key={t.other} className="flex justify-between gap-2"><span>{nameOf(t.other)} <span className="font-mono text-xs text-muted">{t.other}</span></span><span className="whitespace-nowrap">{Math.round(t.imp) === 0 ? "0 MW" : t.imp > 0 ? `${fmt(t.imp)} MW in` : `${fmt(-t.imp)} MW out`}{isDayView && demandNow && Math.round(t.imp) !== 0 ? <span className="text-muted" data-tie-share={t.other}>, {pct((Math.abs(t.imp) / demandNow) * 100)}% of demand</span> : null}</span></li>)}
                  </ul>
                ) : "none reported"}</dd>
              </div>
              <div>
                <dt className="text-xs text-muted">Hub price this {unit}</dt>
                <dd>{v3 && PAUSED_PRICE[pick.id] ? <span data-price-paused={pick.id} title={PAUSED_PRICE[pick.id]} className="cursor-help border-b border-dotted border-muted italic text-muted">{PAUSED_WORDS}</span> : HELD_PRICE[pick.id] ? <span data-price-held={pick.id} title={HELD_PRICE[pick.id]} className="cursor-help border-b border-dotted border-muted italic text-muted">{HELD_WORDS}</span> : pick.id === "PJM" ? "Not shown: PJM's prices are licensed" : (() => { const p = priceOf(view, !!v3, pick.id, hour); return p !== null ? <>{p.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 })} USD/MWh <span className="text-xs text-muted">({view.priceKind(pick.id)})</span></> : (pick.iso ? `Not held for this ${unit}` : "No public hub price in the warehouse"); })()}
                  {pricesOn && pick.id !== "PJM" && priceRange ? <span className="block text-xs text-muted" data-price-range="1">Over the period shown: {priceRange.lo.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 })} to {priceRange.hi.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 })} USD/MWh, {priceRange.n.toLocaleString("en-US")} {unit}s held.</span> : null}</dd>
              </div>
              <div>
                <dt className="text-xs text-muted">Carbon intensity of generation</dt>
                <dd>{(() => { const c = view.intensity(pick.id, hour); return c !== null ? <>{view.kind === "live" && pick.intensity_ts ? <Num check={`series|carbon_intensity_hourly|eia930:${pick.id}|intensity_generation|${pick.intensity_ts}`} raw={c}>{shown(c)}</Num> : fmt(c)} kg CO2/MWh <span className="text-xs text-muted">({view.kind === "live" ? "the latest hour held" : "that day"})</span></> : "Not held"; })()}</dd>
              </div>
              {batteriesOn ? (
                <div>
                  <dt className="text-xs text-muted">Its batteries</dt>
                  <dd>{view.batteryReported(pick.id) ? (() => { const b = view.battery(pick.id, hour); return b === null ? "Not reported for this hour" : <>{b >= 0 ? `discharging ${fmt(b)} MW` : `charging ${fmt(-b)} MW`} <span className="text-xs text-muted">({view.batterySource(pick.id)})</span></>; })() : "Not reported for this period"}</dd>
                </div>
              ) : null}
              <div className="border-t border-rule pt-1.5">
                <dt className="text-xs text-muted">Over the last twelve months</dt>
                <dd>{(() => {
                  const s = supply[pick.id];
                  // session 14000 (review page question 16, its default): a reviewer's view names no held grid's operator
                  // (lib/heldnodes.ts), so NYIS, ISNE, MISO and PJM reach this line, where "the seven ISO grids" read
                  // untrue for them; a reviewer is told the three grids the view opens. The internal view's words stand
                  if (!s) return pick.iso ? "Not held" : reviewer ? REVIEWER_SHARE_WORDS : "Not held: a share needs the grid's demand, which the warehouse holds for the seven ISO grids only";
                  const top = s.neighbours[0];
                  const range3 = s.spread !== null && s.spread > SPREAD ? (Object.keys(MEASURES) as Measure[]).map((k) => s.share[k]).filter((v): v is number => v !== undefined) : null;
                  return (
                    <>
                      {s.hasDemand ? <>Net imports {pct(s.share[HEADLINE]!)} percent of demand ({MEASURES[HEADLINE]})</> : <>Net imports {fmt(s.mwh[HEADLINE] ?? 0)} MWh ({MEASURES[HEADLINE]}; its demand is not held, so no share)</>}.
                      {range3 ? <> The three measures disagree: {pct(Math.min(...range3))} to {pct(Math.max(...range3))} percent ({v3 ? "see the Method note" : "see below"}).</> : null}
                      {top ? <> Largest supplier: {nameOf(top.id)}{top.share !== null ? <>, {pct(top.share)} percent of demand</> : <>, {fmt(top.mwh)} MWh</>}.</> : null}
                      <span className="block text-xs text-muted">{s.months[0]} to {s.months.at(-1)}; {s.daysHeld} days held, {s.daysLeftOut} left out{s.thin ? `, ${s.thin} thin month${s.thin > 1 ? "s" : ""}` : ""}.</span>
                    </>
                  );
                })()}</dd>
              </div>
            </dl>
            {BATTERY_PAGE[pick.id] && !reviewer ? <p className="mt-2 text-sm"><Link href={`/cost-of-power/battery?grid=${BATTERY_PAGE[pick.id]}`}>What a battery earns here</Link></p> : null}
            {v3 ? (
              <div className="mt-2 border-t border-rule pt-2" data-trace={traceOn ? "on" : "off"}>
                <button type="button" onClick={() => setTraceOn(!traceOn)} aria-expanded={traceOn} className="border border-accent px-2 py-0.5 text-sm text-accent">{traceOn ? "Hide the trace" : "Trace the power"}</button>
                {traced ? (
                  <div className="mt-2">
                    {isDayView ? (
                      <div className="mb-1 flex flex-wrap items-center gap-1 text-xs" role="group" aria-label="What the trace covers" data-trace-period={tracePeriod}>
                        <span className="text-muted">Over:</span>
                        {([["day", "this day"], ["month", "its month"], ["view", "the year"]] as const).map(([k, label]) => (
                          <button key={k} type="button" onClick={() => setTracePeriod(k)} aria-pressed={tracePeriod === k} className={`border px-1.5 py-0.5 ${tracePeriod === k ? "border-ink bg-ink text-white" : "border-rule text-ink"}`}>{label}</button>
                        ))}
                      </div>
                    ) : null}
                    <div className="text-xs text-muted" data-trace-frames={`${traced.held}/${traced.frames}`}>
                      {isDayView ? <>{tracePeriod === "day" ? `On ${ts.slice(0, 10)}` : tracePeriod === "month" ? `Over ${new Date(ts).toLocaleString("en-US", { month: "long", year: "numeric", timeZone: "UTC" })}` : `Over ${ts.slice(0, 4)}`}</> : <>Over the period shown</>}
                      {" "}({traced.held === traced.frames ? `${traced.frames.toLocaleString("en-US")} ${unit}${traced.frames === 1 ? "" : "s"}` : `${traced.held.toLocaleString("en-US")} of its ${traced.frames.toLocaleString("en-US")} ${unit}s hold a flow for ${pick.name}; the others add nothing`}),
                      who supplied {pick.name}, and who supplied them</div>
                    {traced.rows.length ? (
                      <ol className="mt-1 list-decimal space-y-1 pl-5 tabular-nums">
                        {traced.rows.map((r) => (
                          <li key={r.id} data-trace-supplier={r.id}>
                            <span>{nameOf(r.id)} <span className="font-mono text-xs text-muted">{r.id}</span>: {pct(r.share)} percent, {fmt(r.mwh)} MWh</span>
                            {r.via.length ? (
                              <ul className="text-xs text-muted">
                                {r.via.map((x) => <li key={x.id} data-trace-via={x.id}>supplied by {nameOf(x.id)} <span className="font-mono text-xs">{x.id}</span>: {pct(x.share)} percent of what {r.id} took in, {fmt(x.mwh)} MWh</li>)}
                              </ul>
                            ) : <div className="text-xs text-muted" {...(r.island ? { "data-trace-island": r.id } : {})}>{r.island ?? "no neighbour supplied it on net"}</div>}
                          </li>
                        ))}
                      </ol>
                    ) : <p className="mt-1">No neighbour supplied it on net over this period.</p>}
                    <div className="mt-1" data-trace-note="1"><Fold label="What a trace is"><p className="m-0 max-w-[68ch] text-sm">
                      {fmt(traced.inMwh)} MWh came in on net from the neighbours listed{traced.outMwh > 0 ? <>; {fmt(traced.outMwh)} MWh went out to the others</> : null}. A share is of that inflow.
                      These are physical flows over the ties, as each balancing authority reported them: not contracts, and not where the power was generated. A supplier&apos;s own suppliers are its net inflows over the same period; nothing says their power is the power passed on.
                    </p></Fold></div>
                  </div>
                ) : null}
              </div>
            ) : null}
            {/* session 8013 (chain 505, part C): the authority's own facts and its region's sum, under what the panel shows; only where the whole country's index is held (the Grid tool), so /network's panel is as it was */}
            {baRegions?.[pick.id] ? <AuthorityFacts code={pick.id} region={baRegions[pick.id].code} /> : null}
          </aside>
        ) : null}
      </div>
      <div className="mt-2 flex flex-wrap items-center gap-4 text-xs text-muted">
        <span>{shape === "map" ? "Hover a region for its name and figures, click it for its panel; hover a tie for its megawatts. A tie's dash runs from the exporter to the importer; it is wider as the flow is larger. Zoom with the wheel, two fingers or the buttons; drag to move a zoomed map." : shape === "gravity" ? "Hover a circle for its name, click it for its panel." : "Drag to rotate, scroll or pinch to zoom, click or tap a grid; it turns slowly until touched."}</span>
        <span className="flex items-center gap-1">Carbon intensity of generation:
          <span className="inline-block h-2 w-24" style={{ background: "linear-gradient(90deg, var(--color-intensity-low), var(--color-intensity-mid), var(--color-intensity-high))" }} /> {fmt(lo)} to {fmt(hi)} kg CO2/MWh; grey: not held.
          {view.kind === "live" ? <> The color updates daily (latest hour {ciTs.slice(0, 13).replace("T", " ")}:00 UTC); the links and demand, hourly.</> : <> In a story, each day&apos;s own.</>}</span>
        {shape === "gravity" ? <span data-gravity-key="1">Circle: the grid&apos;s net generation; nearer the center, a net importer.<Tip label="the gravity key" id="net-gravity-key">Circle: the grid&apos;s net generation in the hour shown (EIA-930), its area to scale with the Lower 48&apos;s at the center. Nearer the center: a net importer; farther out: a net exporter, by its net imports as a share of its generation (a quarter or more is the full pull); on the dashed ring: neither. {(() => { const w = notDrawnWords(snap.nodes.map((n) => n.id)); return w.charAt(0).toUpperCase() + w.slice(1); })()} are drawn in the Network and Map shapes: their generation is not in the live set. A dashed outline: generation not held for the hour.</Tip></span>
          : shape === "map" ? <span data-map-key="1">Region: the balancing authority&apos;s area as the boundary file gives it; the line on the map says what that file is. {batteriesOn ? <>Ring: batteries reported for the {unit}, fuller as they discharge, emptier as they charge, as in the Network view. </> : null}The prices&apos; ring is drawn in the Network view; the panel holds its numbers here.</span>
          : <span>Sphere: demand (the seven ISOs) or interchange volume (the others)</span>}
        {batteriesOn && shape === "network" ? <span>Ring: batteries reported for the hour, fuller as they discharge, emptier as they charge.</span> : null}
        {pricesOn && shape === "network" ? <span data-price-legend="1">Outer ring: the hub price, heavier as it is higher, on the grids with a public price held for the {unit} shown ({priceRings}); the heaviest is {priceMax.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 })} USD/MWh, the highest of the period shown.</span> : null}
      </div>
      <label className="mt-3 block text-sm">Show a balancing authority:{" "}
        <select className="w-full max-w-md border border-rule bg-panel px-2 py-1 text-sm sm:w-auto" value={pick?.id ?? ""} onChange={(e) => setPick(snap.nodes.find((n) => n.id === e.target.value) ?? null)}>
          <option value="">none</option>
          {[...snap.nodes].sort((a, b) => a.name.localeCompare(b.name)).map((n) => <option key={n.id} value={n.id}>{n.name} ({n.id})</option>)}
        </select>
      </label>
      <details className="mt-4 border-t border-rule pt-2 text-sm">
        <summary className="cursor-pointer font-serif text-lg text-accent">{pick ? `${pick.name}'s neighbours, last twelve months` : "A grid's neighbours, last twelve months"}</summary>
        {pick && supply[pick.id] ? (
          <div className="mt-2 overflow-x-auto">
            <table className="w-full min-w-[420px] text-sm tabular-nums">
              <thead><tr className="bg-accent text-left text-white"><th className="px-2 py-1 font-normal">Neighbour</th><th className="px-2 py-1 text-right font-normal">Net imports, MWh</th><th className="px-2 py-1 text-right font-normal">Share of demand</th></tr></thead>
              <tbody>
                {supply[pick.id].neighbours.map((n) => (
                  <tr key={n.id} className="border-b border-rule"><td className="px-2 py-1">{nameOf(n.id)} <span className="font-mono text-xs text-muted">{n.id}</span></td><td className="px-2 py-1 text-right">{fmt(n.mwh)}</td><td className="px-2 py-1 text-right">{n.share === null ? "" : `${pct(n.share)} percent`}</td></tr>
                ))}
              </tbody>
            </table>
            <p className="mt-1 text-xs text-muted">Positive: the neighbour supplied {pick.name}; negative: {pick.name} supplied it. Over the held days of {supply[pick.id].months[0]} to {supply[pick.id].months.at(-1)}, as {pick.name} reported each tie.</p>
          </div>
        ) : pick ? (
          // session 8604 (the reader's read, row 3): a grid is chosen, and the table holds none of its twelve months: say that, not "Click a grid"
          <p className="mt-2 max-w-3xl" data-neighbours-not-held={pick.id}>Not held for {pick.name}: the neighbours&apos; twelve months need a grid&apos;s demand, which the table behind them (ba_supply_monthly) {reviewer ? "gives this view for ERCOT, CAISO and SPP only" : "holds for the seven ISO grids only"}.</p>
        ) : <p className="mt-2 text-muted">Click a grid, or choose one above.</p>}
      </details>
    </div>
  );
}
