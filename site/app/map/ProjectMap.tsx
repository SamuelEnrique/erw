"use client";

// Session 167: the project map, one page. The reader's choices (kind, grid, technology, status, state, size), every
// list a multi-select with "Select all" and "Clear", kept in the address; the summary sentence and the totals by status
// of what is chosen; the map with hover, a click on a state that chooses it, a click on a unit that opens its card; the
// table by technology of what is chosen. Everything is computed in the browser from the page's own copy of the tables
// (data/map.json, lib/projectmap.ts). The card's fields of the same file are read once, at the first click on a unit,
// from /map/card (built with the site): they would more than double what a phone loads with the page.
import { useCallback, useEffect, useMemo, useRef, useState, useSyncExternalStore, type ReactNode } from "react";
import { geoAlbersUsa } from "d3-geo";
import { baseStyle, token, useEChart } from "@/components/echarts";
import { InputPanel, Tip, ToolSection, ToolTable } from "@/components/tool/ToolPage";
import { STATES } from "@/lib/regions";
import {
  COLOR, COLOR_KEY, DATE_WORDS, EVERYTHING, KIND, PLACED_AT, SOURCE_RULE, cardOf, circleOf, clickState, dateOf, ercotCompletedIsSigned, nearOf, nearest, one, optionsOf, parseChoice, queryOf, select, sizeOf,
  sourceOf, sourceWords, statusWords, tidy, toggle, totals, whole,
  type CardPart, type Choice, type Filter, type MapFace, type MapFile, type SourceKind,
} from "@/lib/projectmap";
import { LINE_LAYERS, getter, partsOf, sourceLine, type LineFile } from "@/lib/maplayers";

// Session 2300 (chain 087): every figure this component computes carries data-source (lib/projectmap.ts, sourceOf) and
// sits beside a hover tip with the same words: the tables, the vintage and the rule. The kind of a status group or a
// kind index, for the source: EIA's units, the queue or the tracker.
const SOURCE_KIND: SourceKind[] = ["units", "units", "queue", "datacenter"];
const srcOf = (f: MapFace, k: number) => sourceOf(f, SOURCE_KIND[k], SOURCE_RULE.chosen);

const NAME_TO_CODE: Record<string, string> = Object.fromEntries(Object.entries(STATES).map(([code, name]) => [name, code]));
const never = () => () => {};
/** Point size in pixels: area grows with MW, clamped for legibility (the older maps' rule). */
const size = (mw: number | null) => Math.min(18, Math.max(3, 2 + Math.sqrt(Math.max(mw ?? 0, 0)) * 0.2));
// us-atlas's albers files are drawn with geoAlbersUsa().scale(1300).translate([487.5, 305]) on a 975 x 610 plane; the
// rows use the same projection, so they sit on the state outlines (as both earlier versions did)
const projection = geoAlbersUsa().scale(1300).translate([487.5, 305]);
const HEAVY = new Set(["u", "v", "ts"]);   // EIA's statuses under construction: the heavier ring
const KIND_WORD = ["Generating units", "Generating units", "Queue positions", "Datacenters"];

const and = (words: string[]) => (words.length < 2 ? words.join("") : `${words.slice(0, -1).join(", ")} and ${words.at(-1)}`);
const or = (words: string[]) => (words.length < 2 ? words.join("") : `${words.slice(0, -1).join(", ")} or ${words.at(-1)}`);
const ROW_KIND = ["Operating unit", "Planned unit", "Queue position", "Datacenter"];
/** The most rows the list under the map draws; it says when there are more. */
export const NEAR_ROWS_DRAWN = 1000;

export function ProjectMap({ file: f, statesGeo, serverSearch = "" }: { file: MapFace; statesGeo: unknown; serverSearch?: string }) {
  // the choice: what the address says until the reader changes it; every change is written back to the address.
  // session 7537: `serverSearch`, the address read when there is no window (the page passes none; a drawing of the
  // component to HTML passes the address of the view it draws)
  const search = useSyncExternalStore(never, () => window.location.search, () => serverSearch);
  const fromAddress = useMemo(() => parseChoice(search, f), [search, f]);
  const [own, setOwn] = useState<Choice | null>(null);
  const choice = own ?? fromAddress;
  const change = useCallback((fn: (c: Choice) => Choice) => setOwn((prev) => fn(prev ?? fromAddress)), [fromAddress]);
  useEffect(() => {
    if (own) window.history.replaceState(window.history.state, "", `${window.location.pathname}${queryOf(own, f)}${window.location.hash}`);
  }, [own, f]);
  const [card, setShown] = useState<number | null>(null);
  // the card's fields: read once, at the first click on a unit, from /map/card (the same file, built with the site)
  const [part, setPart] = useState<CardPart | { error: string } | "loading" | null>(null);
  // session 8014 (chain 581, part D): the line layers, each off as the page opens; a layer's file is read once, when
  // its switch is first turned on (lib/maplayers.ts, app/map/lines/[name])
  const [lineOn, setLineOn] = useState<string[]>([]);
  const [lineFiles, setLineFiles] = useState<Record<string, LineFile | { error: string } | "loading">>({});
  const toggleLine = useCallback((key: string) => {
    setLineOn((on) => (on.includes(key) ? on.filter((k) => k !== key) : [...on, key]));
    setLineFiles((had) => {
      if (had[key]) return had;
      fetch(`/map/lines/${key}`)
        .then(async (r) => (r.ok ? ((await r.json()) as LineFile) : { error: `HTTP ${r.status}` }))
        .catch((e: Error) => ({ error: e.message }))
        .then((file) => setLineFiles((now) => ({ ...now, [key]: file })));
      return { ...had, [key]: "loading" };
    });
  }, []);
  const reading = useRef(false);
  const setCard = useCallback((i: number | null) => {
    setShown(i);
    if (i === null || reading.current) return;
    reading.current = true;
    setPart("loading");
    fetch("/map/card")
      .then(async (r) => (r.ok ? ((await r.json()) as CardPart) : { error: `HTTP ${r.status}` }))
      .catch((e: Error) => ({ error: e.message }))
      .then((p) => { setPart(p); if ("error" in p) reading.current = false; });
  }, []);

  const xy = useMemo(() => {
    const x: (number | null)[] = [], y: (number | null)[] = [];
    for (let i = 0; i < f.k.length; i++) {
      const p = f.la[i] === null || f.lo[i] === null ? null : projection([f.lo[i] as number, f.la[i] as number]);
      x.push(p ? Math.round(p[0] * 10) / 10 : null);
      y.push(p ? Math.round(p[1] * 10) / 10 : null);
    }
    return { x, y };
  }, [f]);
  const picked = useMemo(() => select(f, choice), [f, choice]);
  const sum = useMemo(() => totals(f, picked), [f, picked]);
  const drawn = useMemo(() => picked.filter((i) => xy.x[i] !== null), [picked, xy]);
  const kindOn = (k: number) => choice.kind === null || choice.kind.includes(k);
  // session 7537 (the read of /map as a developer checking what is planned within 30 miles of a site): the point and
  // the distance, the rows chosen nearest first, and the circle on the drawing
  const near = useMemo(() => nearOf({ at: choice.at, within: choice.within }), [choice.at, choice.within]);
  const nearRows = useMemo(() => (near ? nearest(f, picked, near) : []), [f, picked, near]);
  const ring = useMemo(() => {
    if (!near) return null;
    const at = projection([near.lo, near.la]);
    const circle = circleOf(near).map((p) => projection([p.lo, p.la])).filter((p): p is [number, number] => p !== null);
    return { at, circle };
  }, [near]);
  // the grids whose queue positions the file holds, and the seven ISOs it holds none of (lib/resources.ts, QUEUE_GRIDS)
  const queueGrids = useMemo(() => {
    const has = new Set<number>();
    for (let i = f.kinds[KIND.queue].start; i < f.kinds[KIND.queue].start + f.kinds[KIND.queue].rows; i++) has.add(f.g[i]);
    const isos = f.grids.map((g, gi) => ({ g, gi })).filter(({ g }) => g.slug !== "outside" && g.slug !== "none");
    return { drawn: isos.filter(({ gi }) => has.has(gi)).map(({ g }) => g.name), missing: isos.filter(({ gi }) => !has.has(gi)) };
  }, [f]);

  // the line layers turned on and read, each line's parts in the drawing's own coordinates
  const lineDrawn = useMemo(() => LINE_LAYERS.filter((l) => lineOn.includes(l.key)).flatMap((l) => {
    const file = lineFiles[l.key];
    if (!file || file === "loading" || "error" in file) return [];
    const data: { coords: [number, number][]; li: number; layer: string }[] = [];
    for (let i = 0; i < file.rows.length; i++) {
      for (const part of partsOf(file, i)) {
        const coords = part.map((p) => projection(p)).filter((p): p is [number, number] => p !== null);
        if (coords.length > 1) data.push({ coords, li: i, layer: l.key });
      }
    }
    return [{ l, file, data }];
  }), [lineOn, lineFiles]);

  // the chart's handlers read the newest setters through refs (the chart is built once and redrawn)
  const act = useRef({ change, setCard });
  useEffect(() => { act.current = { change, setCard }; }, [change, setCard]);
  const chosenStates = choice.state;
  const box = useEChart(
    (chart, lib) => {
      lib.registerMap("erw-us-one", statesGeo);
      const st = baseStyle();
      const panel = token("panel"), paper = token("paper"), rule = token("rule"), ink = token("ink"), muted = token("muted"), accent = token("accent");
      const color = f.techs.map((t) => token(`var(${COLOR[t.slug] ?? "--color-fuel-other"})`));
      const byKind = f.kinds.map(() => [] as number[]);
      for (const i of drawn) byKind[f.k[i]].push(i);
      const series = f.kinds.map((k, ki) => ({
        name: k.name, type: "scatter", coordinateSystem: "geo", progressive: 4000, emphasis: { scale: 1.6 },
        data: byKind[ki].map((i) => {
          const c = color[f.t[i]];
          if (ki === KIND.datacenter) return { value: [xy.x[i], xy.y[i], i], symbol: "diamond", symbolSize: 9, itemStyle: { color: panel, borderColor: ink, borderWidth: 1.2, opacity: 0.95 } };
          if (ki === KIND.queue) return { value: [xy.x[i], xy.y[i], i], symbol: "triangle", symbolSize: size(f.mw[i]) + 2, itemStyle: { color: "transparent", borderColor: c, borderWidth: 1, opacity: 0.85 } };
          if (ki === KIND.planned) return { value: [xy.x[i], xy.y[i], i], symbol: "emptyCircle", symbolSize: size(f.mw[i]), itemStyle: { color: c, borderColor: c, borderWidth: HEAVY.has(f.statuses[f.st[i]].slug) ? 1.6 : 1, opacity: 0.9 } };
          return { value: [xy.x[i], xy.y[i], i], symbol: "circle", symbolSize: size(f.mw[i]), itemStyle: { color: c, borderColor: panel, borderWidth: 0.4, opacity: 0.78 } };
        }),
      }));
      // session 8014: the line layers turned on, under the marks
      for (const { l, data } of lineDrawn) {
        series.push({ name: l.label, type: "lines", coordinateSystem: "geo", polyline: true, z: 1, progressive: 2000,
          data, lineStyle: { color: token(`var(${l.color})`), width: l.width, opacity: 0.55 }, emphasis: { lineStyle: { width: l.width + 1.5, opacity: 1 } } } as unknown as (typeof series)[number]);
      }
      // session 7537: the point and its circle, drawn over the rows; they answer to no hover and no click
      if (ring) {
        series.push({ name: "The distance chosen", type: "lines", coordinateSystem: "geo", polyline: true, silent: true, z: 5,
          data: [{ coords: ring.circle }], lineStyle: { color: accent, width: 1.5, type: "dashed", opacity: 0.95 } } as unknown as (typeof series)[number]);
        if (ring.at) series.push({ name: "The point chosen", type: "scatter", coordinateSystem: "geo", silent: true, z: 6, symbol: "pin", symbolSize: 20,
          data: [{ value: [ring.at[0], ring.at[1]], itemStyle: { color: accent } }] } as unknown as (typeof series)[number]);
      }
      const chosen = (chosenStates ?? []).map((s) => STATES[f.states[s]]).filter(Boolean);
      chart.setOption({
        animation: false, textStyle: st.textStyle,
        toolbox: { ...st.toolbox("erw-project-map"), feature: { restore: { title: "Reset zoom" }, saveAsImage: st.toolbox("erw-project-map").feature.saveAsImage } },
        tooltip: {
          ...st.tooltip, trigger: "item",
          formatter: (p: { componentType: string; name?: string; value?: number[]; data?: { li?: number; layer?: string } }) => {
            if (p.componentType === "geo") return `${p.name}: click to choose it, click again to take it away`;
            if (p.data && typeof p.data.li === "number" && p.data.layer) {
              const hit = lineDrawn.find((x) => x.l.key === p.data?.layer);
              if (!hit) return "";
              const h = hit.l.hover(getter(hit.file, p.data.li));
              const esc = (t: string) => t.replace(/</g, "&lt;");
              return `<div style="max-width:17rem;white-space:normal"><strong>${esc(h.name)}</strong><br/>${esc(h.operator)}<br/>${esc(h.size)}<br/>`
                + `<span style="color:${muted}">State: not in the source (a line crosses states). ${esc(sourceLine(hit.file, hit.l))}</span></div>`;
            }
            const i = (p.value as number[] | undefined)?.[2];
            if (typeof i !== "number") return "";
            const kind = f.k[i], mw = f.mw[i];
            const name = (f.names[f.n[i]] || "No name in the source").replace(/</g, "&lt;");
            const what = kind === KIND.datacenter ? "Datacenter" : f.techs[f.t[i]].name;
            const st2 = f.statuses[f.st[i]].name;
            const grid = f.grids[f.g[i]];
            return `<div style="max-width:17rem;white-space:normal"><strong>${name}</strong><br/>`
              + `${what}, ${mw === null ? "MW not stated" : `${one(mw)} MW${kind === KIND.queue ? " requested" : ""}`}<br/>`
              + `<span style="color:${muted}">${kind === KIND.queue ? "Queue position, " : ""}${st2}, ${f.states[f.s[i]] || "state not stated"}${grid.slug === "none" ? "" : `, ${grid.name}`}${f.d[i] ? `, ${dateOf(f.d[i])} (${DATE_WORDS[kind]})` : ""}. Click for its card.</span></div>`;
          },
        },
        geo: {
          map: "erw-us-one", roam: true, scaleLimit: { min: 1, max: 20 }, projection: { project: (p: number[]) => p, unproject: (p: number[]) => p },
          top: 24, bottom: 4, left: 4, right: 4, itemStyle: { areaColor: paper, borderColor: rule, borderWidth: 0.7 }, emphasis: { itemStyle: { areaColor: panel }, label: { show: false } },
          select: { disabled: true }, tooltip: { show: true },
          regions: chosen.map((name) => ({ name, itemStyle: { areaColor: panel, borderColor: accent, borderWidth: 1.5 } })),
        },
        series,
      }, true);
      chart.off("click");
      chart.on("click", (p) => {
        if (p.componentType === "series") { const i = (p.value as number[] | undefined)?.[2]; if (typeof i === "number") act.current.setCard(i); return; }
        if (p.componentType !== "geo") return;
        const code = NAME_TO_CODE[p.name as string];
        const s = code ? f.states.indexOf(code) : -1;
        if (s >= 0) act.current.change((c) => ({ ...c, state: clickState(c.state, s, f.states.length) }));
      });
    },
    [drawn, chosenStates, xy, f, statesGeo, ring, lineDrawn],
  );

  const cardBox = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (card !== null && cardBox.current && window.innerWidth < 1024) cardBox.current.scrollIntoView({ behavior: "smooth", block: "nearest" });
  }, [card]);

  const set = (which: Filter, list: number[] | null) => change((c) => ({ ...c, [which]: tidy(list, optionsOf(f, which).length) }));
  const reset = () => { setOwn({ ...EVERYTHING }); setCard(null); };
  const sized = sizeOf(choice.min, -1) >= 0 || sizeOf(choice.max, -1) >= 0;
  const notDrawn = picked.length - drawn.length;
  const queueOn = kindOn(KIND.queue);

  return (
    <div className="grid gap-8 lg:grid-cols-[260px_minmax(0,1fr)]">
      <aside>
        <InputPanel title="Choose" note={<>The map, the totals and the table follow these choices, and the address keeps them, so a view can be shared. Nothing you choose leaves this page.</>}>
          <Multi which="kind" label="Kind" names={f.kinds.map((k) => k.name)} list={choice.kind} set={set} open shown={f.kinds.map((k) => k.rows > 0)} />
          <Multi which="grid" label="Grid" names={f.grids.map((g) => g.name)} list={choice.grid} set={set} />
          <Multi which="tech" label="Technology" names={f.techs.map((t) => t.name)} list={choice.tech} set={set} shown={f.techs.map((t) => t.slug !== "datacenter" || f.kinds[KIND.datacenter].rows > 0)} />
          <Multi which="status" label="Status" names={f.statuses.map((s) => s.name)} list={choice.status} set={set}
            shown={f.statuses.map((s) => kindOn(s.kind))} groups={f.statuses.map((s) => KIND_WORD[s.kind])} />
          <Multi which="state" label="State (or click one on the map)" names={f.states.map((s) => s || "Not stated")} list={choice.state} set={set} columns
            titles={f.states.map((s) => STATES[s] ?? "No state in the source")} />
          <div className="mt-3 text-xs uppercase tracking-wide text-muted">Size, MW</div>
          <div className="mt-1 flex items-center gap-2 text-sm">
            <input className="w-20 border border-rule bg-white px-2 py-1" inputMode="decimal" placeholder="from" aria-label="Smallest size, MW" value={choice.min}
              onChange={(e) => { const v = e.target.value; change((c) => ({ ...c, min: v })); }} data-map-choice="min" />
            <span className="text-muted">to</span>
            <input className="w-20 border border-rule bg-white px-2 py-1" inputMode="decimal" placeholder="to" aria-label="Largest size, MW" value={choice.max}
              onChange={(e) => { const v = e.target.value; change((c) => ({ ...c, max: v })); }} data-map-choice="max" />
          </div>
          {/* session 7537: a point and a distance (lib/projectmap.ts, nearOf); the list below the map follows them */}
          <div className="mt-3 text-xs uppercase tracking-wide text-muted">
            Near a point
            <Tip id="map-near" label="how the distance is measured">
              Type a point as latitude, longitude in decimal degrees (for example 32.4487, -99.7331, the form a web map copies), or press &quot;Measure from this row&quot; on a row&apos;s card; then a distance in miles. Both are needed. The distance is the great-circle distance on a sphere of the Earth&apos;s mean radius, 3,958.8 miles, from each row&apos;s own point, not its site: EIA&apos;s coordinates of the unit&apos;s plant for a unit, the county&apos;s, city&apos;s or town&apos;s point for a queue position, and for a datacenter the operator&apos;s own coordinates, its city&apos;s or town&apos;s point or its county&apos;s point (the list&apos;s &quot;Placed at&quot; says which). Both ends are counted in; a row with no point is left out. The list under the map gives every row within it, nearest first.
            </Tip>
          </div>
          <div className="mt-1 flex flex-wrap items-center gap-2 text-sm">
            <input className="w-44 border border-rule bg-white px-2 py-1" inputMode="decimal" placeholder="latitude, longitude" aria-label="A point: latitude, longitude in decimal degrees" value={choice.at}
              onChange={(e) => { const v = e.target.value; change((c) => ({ ...c, at: v })); }} data-map-choice="at" />
            <span className="text-muted">within</span>
            <input className="w-16 border border-rule bg-white px-2 py-1" inputMode="decimal" placeholder="miles" aria-label="Distance from the point, miles" value={choice.within}
              onChange={(e) => { const v = e.target.value; change((c) => ({ ...c, within: v })); }} data-map-choice="within" />
            <span className="text-muted">miles</span>
          </div>
          {/* session 8014 (chain 581, part D): the line layers, each a switch, off as the page opens */}
          <div className="mt-3 text-xs uppercase tracking-wide text-muted">
            Lines on the map
            <Tip id="map-lines" label="the line layers and what is not drawn">
              Transmission lines of 230 kV and above are HIFLD&apos;s Electric Power Transmission Lines, and the HGL pipelines are EIA&apos;s layer of January 2020, both as Penn State&apos;s PASDA serves them; each is simplified for the web, and its hover names its table. EIA&apos;s layers of natural gas, crude oil and petroleum product pipelines, LNG terminals, refineries and underground gas storage are served from a host whose robots file refuses this reader, so they are not drawn; HIFLD&apos;s compressor stations and substations are not in a public service the ERW reads. Every line HIFLD lists at 230 kV or more is drawn alike, whatever its status (in service, under construction, or a status HIFLD does not state) and whether HIFLD inferred its voltage; the date in a line&apos;s hover is the day the ERW read PASDA&apos;s copy, not the date of HIFLD&apos;s data, which the table keeps line by line. The method note says each.
            </Tip>
          </div>
          <ul className="mt-1 space-y-1 text-sm" data-map-lines="1">
            {LINE_LAYERS.map((l) => {
              const file = lineFiles[l.key];
              return (
                <li key={l.key}>
                  <label className="flex items-start gap-2">
                    <input type="checkbox" className="mt-1" checked={lineOn.includes(l.key)} onChange={() => toggleLine(l.key)} data-map-line={l.key} />
                    <span>{l.label}{file === "loading" ? <span className="text-muted"> (reading)</span> : file && "error" in file ? <span className="text-muted"> (not read: {file.error})</span> : null}</span>
                  </label>
                </li>
              );
            })}
          </ul>
          <button type="button" onClick={reset} className="mt-4 border border-rule bg-white px-3 py-1 text-sm hover:text-accent" data-map-reset="1">Reset</button>
        </InputPanel>
      </aside>

      <div className="min-w-0">
        <p className="mb-6 max-w-3xl text-lg leading-relaxed" data-map-summary="1">
          <Sentence f={f} choice={choice} sum={sum} sized={sized} />
          {queueOn && queueGrids.missing.some(({ gi }) => choice.grid === null || choice.grid.includes(gi)) ? (
            <span data-map-queues-drawn="1">
              {" "}Queue positions are those of {and(queueGrids.drawn)} alone: no queue position of {or(queueGrids.missing.map(({ g }) => g.name))} is on this map.
              <Tip id="map-queues-drawn" label="why some queues are not on the map">
                Each grid operator&apos;s own terms decide it: MISO&apos;s pulls are paused while its terms are reviewed, NYISO&apos;s legal notice confers no license, and the ERW holds no queue of PJM. Their generating units, operating and planned, are on the map from EIA&apos;s inventory. The line &quot;The queue positions drawn&quot; of Decisions on this page gives the same rule with its sources.
              </Tip>
            </span>
          ) : null}
        </p>
        <div className="mb-10 space-y-5" data-map-totals="1">
          {[0, 2, 3].map((group) => {
            const tiles = f.statuses.map((s, i) => ({ s, t: sum.byStatus[i] })).filter(({ s, t }) => t.rows > 0 && (group === 0 ? s.kind <= KIND.planned : s.kind === group));
            if (!tiles.length) return null;
            return (
              <div key={group}>
                <h3 className="mb-2 text-xs uppercase tracking-wide text-muted">
                  {group === 0 ? "Generating units, by EIA's status" : group === KIND.queue ? "Queue positions, by status (MW requested)" : "Datacenters, by status (MW where stated)"}
                  <Tip id={`map-totals-${group}`} label={`the totals of ${KIND_WORD[group].toLowerCase()}`}>
                    {sourceWords(f, SOURCE_KIND[group], SOURCE_RULE.chosen)} {group === KIND.datacenter ? "The MW is summed over the facilities that state one; the count under it says how many do." : group === KIND.queue ? `The MW is what each position asks to connect, not a load. ${ercotCompletedIsSigned(f)
                      ? "For ERCOT's positions, \"Completed\" is a signed interconnection agreement, built or not: ERCOT's report has no status column, and this copy of the queue predates the connector's reading of ERCOT's own milestones (docs/methods/energy_projects.md)."
                      : "For ERCOT's positions, \"Completed\" is a position ERCOT approved to synchronize, and a signed agreement alone is \"Active\": the connector reads ERCOT's own milestones (docs/methods/energy_projects.md)."}` : "The MW is nameplate capacity, summed over the units of the status. \"Operating\" is EIA's operating inventory: it also holds units on standby and units out of service, some not expected back within the next calendar year (EIA's codes SB, OA and OS; a unit's card names its code)."}
                  </Tip>
                </h3>
                <div className="grid grid-cols-2 gap-x-5 gap-y-4 sm:grid-cols-3 xl:grid-cols-4">
                  {tiles.map(({ s, t }) => (
                    <Tile key={s.slug} label={s.name} value={<span data-map-total={s.slug} data-source={srcOf(f, s.kind)}>{t.withMw ? whole(t.mw) : "not stated"}</span>} unit={t.withMw ? "MW" : undefined}
                      note={s.kind === KIND.queue ? count(t.rows, "position") : s.kind === KIND.datacenter ? <>{count(t.rows, "facility", "facilities")}, {t.withMw ? `MW stated at ${whole(t.withMw)}` : "no MW stated"}</> : count(t.rows, "unit")} />
                  ))}
                </div>
              </div>
            );
          })}
        </div>

        <ToolSection title="The map" id="map"
          note={<>Drag to move, scroll or pinch to zoom, hover for a row, click a unit for its card, click a state to choose it.{notDrawn ? <> <span data-map-not-drawn="1" data-source={sourceOf(f, "all", "the rows chosen whose source gives no place on the drawing")}>{whole(notDrawn)}</span> of the rows chosen have no place on the drawing (Puerto Rico, or no location in the source); they are in the totals and the table.</> : null}
            <Tip id="map-drawn" label="the rows on the map">{sourceWords(f, "all", "every row chosen that has a place on the drawing is a mark")} A mark&apos;s hover names its table, its vintage and its row.</Tip></>}>
          <div ref={box} role="img" aria-label={`Map of ${whole(drawn.length)} rows chosen`} className="w-full border border-rule bg-panel"
            style={{ aspectRatio: "975 / 640", minHeight: 240 }} data-map-drawn={drawn.length} />
          <Key f={f} picked={picked} />
          {/* session 30042: a held table's layer (the datacenters) is a line here as a held queue is; it is named whatever kind is chosen */}
          {f.held.some((h) => queueOn || h.grid === "datacenter") ? (
            <ul className="mt-1 text-xs text-muted" data-map-held="1">
              {f.held.filter((h) => queueOn || h.grid === "datacenter").map((h) => (
                <li key={h.grid} title={h.grid === "datacenter" ? `The datacenter tracker's rows are not drawn or counted on this map: ${h.words}. Its sources are news publishers and operators whose permission is not recorded yet.` : `${h.name}'s queue positions are not drawn or counted on this map: ${h.words}. The Method note says why.`}>
                  <span className="border-b border-dotted border-muted">{h.grid === "datacenter" ? h.name : `${h.name} queue positions`}: {h.words}</span>
                </li>
              ))}
            </ul>
          ) : null}
          <div ref={cardBox} className="mt-4">
            <UnitCard f={f} part={part} i={card} close={() => setCard(null)} measure={(at) => change((c) => ({ ...c, at }))} />
          </div>
        </ToolSection>

        {near ? <NearList f={f} near={near} rows={nearRows} open={setCard} /> : null}

        <ByTechnology f={f} sum={sum} kindOn={kindOn} />
      </div>
    </div>
  );
}

const count = (n: number, word: string, words = `${word}s`) => `${whole(n)} ${n === 1 ? word : words}`;

/** A total by status: version 2's headline number, smaller, so that a status for each of EIA's codes fits a phone. */
function Tile({ label, value, unit, note }: { label: string; value: ReactNode; unit?: string; note: ReactNode }) {
  return (
    <div className="border-t-2 border-accent pt-1.5">
      <div className="text-[11px] uppercase leading-snug tracking-wide text-muted">{label}</div>
      <div className="mt-0.5 font-serif text-xl tabular-nums text-ink sm:text-2xl">{value}{unit ? <span className="ml-1 font-sans text-xs text-muted">{unit}</span> : null}</div>
      <div className="text-xs leading-snug text-muted">{note}</div>
    </div>
  );
}

/** One list of the panel: every option a checkbox, with "Select all" and "Clear". Folded, its summary says how much is chosen. */
function Multi({ which, label, names, list, set, open, shown, groups, columns, titles }: {
  which: Filter; label: string; names: string[]; list: number[] | null; set: (w: Filter, l: number[] | null) => void; open?: boolean;
  shown?: boolean[]; groups?: string[]; columns?: boolean; titles?: string[];
}) {
  const said = list === null ? "all" : list.length === 0 ? "none" : list.length === 1 ? names[list[0]] : `${list.length} of ${names.length}`;
  const on = (i: number) => list === null || list.includes(i);
  const items: ReactNode[] = [];
  let group = "";
  names.forEach((name, i) => {
    if (shown && !shown[i]) return;
    if (groups && groups[i] !== group) {
      group = groups[i];
      items.push(<li key={`g-${group}`} className="col-span-full mt-1 text-[11px] uppercase tracking-wide text-muted">{group}</li>);
    }
    items.push(
      <li key={i}>
        <label className="flex items-start gap-1.5 py-0.5 text-sm normal-case tracking-normal text-ink" title={titles?.[i]}>
          <input type="checkbox" className="mt-1" checked={on(i)} onChange={() => set(which, toggle(list, i, names.length))} data-map-option={`${which}|${i}`} />
          <span>{name}</span>
        </label>
      </li>,
    );
  });
  return (
    <details className="mt-3 border-t border-rule pt-2" open={open} data-map-filter={which}>
      <summary className="cursor-pointer text-xs uppercase tracking-wide text-muted">
        {label}: <span className="normal-case tracking-normal text-ink" data-map-said={which}>{said}</span>
      </summary>
      <div className="mt-1 flex gap-3 text-xs">
        <button type="button" className="underline hover:text-accent" onClick={() => set(which, null)} data-map-all={which}>Select all</button>
        <button type="button" className="underline hover:text-accent" onClick={() => set(which, [])} data-map-clear={which}>Clear</button>
      </div>
      <ul className={columns ? "mt-1 grid max-h-56 grid-cols-3 gap-x-2 overflow-y-auto" : "mt-1"}>{items}</ul>
    </details>
  );
}

function Sentence({ f, choice, sum, sized }: { f: MapFace; choice: Choice; sum: ReturnType<typeof totals>; sized: boolean }) {
  if (sum.rows === 0) return <>Nothing on this map matches these choices.</>;
  const grids = choice.grid === null ? "every grid" : choice.grid.length === 1 ? f.grids[choice.grid[0]].name : `${whole(choice.grid.length)} grids`;
  const states = choice.state === null ? "every state" : choice.state.length === 1 ? (STATES[f.states[choice.state[0]]] ?? "no state stated") : `${whole(choice.state.length)} states`;
  const narrowed = [choice.tech !== null ? "technologies" : "", choice.status !== null ? "statuses" : "", sized ? "sizes" : ""].filter(Boolean);
  // session 7537: the distance chosen, in the sentence's own words
  const near = nearOf(choice);
  const within = near ? <span data-map-near-said="1">, within {near.miles.toLocaleString("en-US")} {near.miles === 1 ? "mile" : "miles"} of {near.la}, {near.lo}</span> : null;
  const [op, pl, q, dc] = sum.byKind;
  const parts: ReactNode[] = [];
  const su = srcOf(f, KIND.operating), sq = srcOf(f, KIND.queue), sd = srcOf(f, KIND.datacenter);
  // chain 1010, AST-06: the operating and the planned units are printed apart, each with its own MW (sum.byKind): a fleet
  // that runs and a list of plans are not one figure (one count and one MW of the two until then). One kind reads as before.
  if (op.rows && pl.rows) parts.push(<span key="u" data-map-units-apart="1"><strong data-source={su}>{whole(op.rows)}</strong> operating units, <strong data-source={su}>{whole(op.mw)} MW</strong>, and <strong data-source={su}>{whole(pl.rows)}</strong> planned units, <strong data-source={su}>{whole(pl.mw)} MW</strong>, of EIA&apos;s inventory of {f.vintage}</span>);
  else if (op.rows || pl.rows) { const one = op.rows ? op : pl; parts.push(<span key="u"><strong data-source={su}>{whole(one.rows)}</strong> {op.rows ? "operating units" : "planned units"} of EIA&apos;s inventory of {f.vintage}, <strong data-source={su}>{whole(one.mw)} MW</strong></span>); }
  if (q.rows) parts.push(<span key="q"><strong data-source={sq}>{whole(q.rows)}</strong> queue positions, <strong data-source={sq}>{whole(q.mw)} MW</strong> requested</span>);
  if (dc.rows) parts.push(<span key="d"><strong data-source={sd}>{whole(dc.rows)}</strong> datacenters, {dc.withMw ? <><strong data-source={sd}>{whole(dc.mw)} MW</strong> stated at <span data-source={sd}>{whole(dc.withMw)}</span> of them</> : <>no MW stated</>}</span>);
  return (
    <>
      In {grids} and {states}{within}{narrowed.length ? `, of the ${and(narrowed)} chosen` : ""}, the map holds{" "}
      {parts.map((p, i) => <span key={i}>{i ? (i === parts.length - 1 ? "; and " : "; ") : ""}{p}</span>)}.
      <Tip id="map-sentence" label="the figures of this sentence">{sourceWords(f, "all", SOURCE_RULE.chosen)} MW is never added across kinds: a unit&apos;s nameplate, a queue position&apos;s request and a datacenter&apos;s stated load are different things.</Tip>
    </>
  );
}

/** The plain key of the marks: what a shape and a color mean, for what is chosen. It toggles nothing. */
function Key({ f, picked }: { f: MapFace; picked: number[] }) {
  const kinds = new Set<number>(), hues = new Set<string>();
  for (const i of picked) { kinds.add(f.k[i]); if (f.k[i] !== KIND.datacenter) hues.add(COLOR[f.techs[f.t[i]].slug] ?? "--color-fuel-other"); }
  const mark = (shape: string) => (
    <svg aria-hidden="true" width="12" height="12" viewBox="0 0 12 12" className="inline-block align-middle">
      {shape === "dot" ? <circle cx="6" cy="6" r="4.5" fill="currentColor" /> : shape === "ring" ? <circle cx="6" cy="6" r="4.2" fill="none" stroke="currentColor" strokeWidth="1.2" />
        : shape === "heavy" ? <circle cx="6" cy="6" r="4" fill="none" stroke="currentColor" strokeWidth="2" /> : shape === "triangle" ? <path d="M6 1.5 L10.5 10 L1.5 10 Z" fill="none" stroke="currentColor" strokeWidth="1.1" />
          : <path d="M6 1 L11 6 L6 11 L1 6 Z" fill="white" stroke="currentColor" strokeWidth="1.2" />}
    </svg>
  );
  return (
    <div className="mt-2 text-xs" data-map-key="1">
      <ul className="flex flex-wrap gap-x-4 gap-y-1">
        {kinds.has(KIND.operating) ? <li className="inline-flex items-center gap-1.5">{mark("dot")}operating unit</li> : null}
        {kinds.has(KIND.planned) ? <li className="inline-flex items-center gap-1.5">{mark("ring")}planned unit</li> : null}
        {kinds.has(KIND.planned) ? <li className="inline-flex items-center gap-1.5">{mark("heavy")}planned, under construction or built and not yet operating</li> : null}
        {kinds.has(KIND.queue) ? <li className="inline-flex items-center gap-1.5">{mark("triangle")}queue position, at its county&apos;s, city&apos;s or town&apos;s point</li> : null}
        {kinds.has(KIND.datacenter) ? <li className="inline-flex items-center gap-1.5">{mark("diamond")}datacenter</li> : null}
        <li className="text-muted">size: MW, above 25 MW (smaller rows{f.kinds[KIND.datacenter].rows ? " and every datacenter" : ""} at one size)</li>
      </ul>
      <ul className="mt-1 flex flex-wrap gap-x-4 gap-y-1">
        {COLOR_KEY.filter((c) => hues.has(c.color)).map((c) => (
          <li key={c.color} className="inline-flex items-center gap-1.5"><span aria-hidden="true" className="inline-block h-2.5 w-2.5 rounded-full" style={{ background: `var(${c.color})` }} />{c.label}</li>
        ))}
      </ul>
    </div>
  );
}

/** Version 1's card (session 16), read from the page's own file: its columns, and the card's fields of the same file. */
function UnitCard({ f, part, i, close, measure }: { f: MapFace; part: CardPart | { error: string } | "loading" | null; i: number | null; close: () => void; measure?: (at: string) => void }) {
  if (i === null) {
    return (
      <aside className="border border-dashed border-rule bg-paper p-3 text-sm text-muted" data-map-card="empty">
        Click a unit on the map for its card: name, capacity, status, operator or developer, date and the table it comes from.
      </aside>
    );
  }
  const name = f.names[f.n[i]] || "No name in the source";
  if (part === null || part === "loading") return <aside className="border border-rule bg-paper p-3 text-sm text-muted" data-map-card="loading">Reading the card of {name}...</aside>;
  if ("error" in part || part.built !== f.built) {
    return (
      <aside className="border border-rule bg-paper p-3 text-sm" role="status" data-map-card="error">
        <span className="font-semibold">The card could not be read</span> for {name}: {"error" in part ? part.error : "the map's file was rebuilt since this page was loaded; reload the page"}.
        <button type="button" onClick={close} className="ml-2 text-muted underline hover:text-accent">Close</button>
      </aside>
    );
  }
  const c = cardOf({ ...f, ...part } as MapFile, i);
  return (
    <aside className="border border-rule bg-paper p-3 text-sm" aria-live="polite" data-map-card={c.id}>
      <div className="mb-1 flex items-start justify-between gap-2">
        <h3 className="font-serif text-lg leading-tight" data-card-name="1">{c.name}</h3>
        <button type="button" onClick={close} className="px-1 text-muted hover:text-accent" aria-label="Close">x</button>
      </div>
      <div className="mb-2 break-all font-mono text-xs text-muted">{c.id}</div>
      <dl className="grid grid-cols-[auto_1fr] gap-x-3 gap-y-1" data-source={`${c.table}|${c.vintage || c.built.slice(0, 10)}|${SOURCE_RULE.row}`}>
        {c.rows.map((r) => (
          <div key={r.key} className="contents">
            <dt className="text-xs text-muted">{r.label}</dt>
            <dd className="min-w-0 break-words" data-card-field={r.key}>{r.table ? <a href={`/data#${r.value}`} className="font-mono underline">{r.value}</a> : r.href ? <a href={r.href} className="underline" data-generator-link={r.href}>{r.value}</a> : r.value}</dd>
          </div>
        ))}
      </dl>
      {c.stories.length ? (
        <div className="mt-2 text-xs" data-card-field="stories">
          Stories:{" "}
          {c.stories.map((u, k) => <a key={u} href={u} className="mr-2 underline" rel="noreferrer" target="_blank">{k + 1}</a>)}
        </div>
      ) : null}
      {/* session 7537: this row's point as the point of "Near a point" */}
      {measure && f.la[i] !== null && f.lo[i] !== null ? (
        <button type="button" className="mt-2 border border-rule bg-white px-2 py-0.5 text-xs hover:text-accent" onClick={() => measure(`${f.la[i]}, ${f.lo[i]}`)} data-card-measure={`${f.la[i]}, ${f.lo[i]}`}>
          Measure from this row ({f.la[i]}, {f.lo[i]})
        </button>
      ) : null}
      <p className="mt-2 text-xs text-muted" data-card-field="read_from">
        Read from the ERW table <code className="font-mono">{c.table}</code>{c.vintage ? `, vintage ${c.vintage}` : ""}, in the page&apos;s own copy built {c.built.slice(0, 10)}.
      </p>
    </aside>
  );
}

/** Session 7537 (the read of /map, rows 1 to 4): every row chosen within the distance of the point, nearest first, by
 *  name, with what the reader needs to tell a unit from a request: its kind, its status in plain words, its MW, what its
 *  date is, and where its point is (a queue position at its county's point is not at its site). A name opens its card. */
export function NearList({ f, near, rows, open }: { f: MapFace; near: { la: number; lo: number; miles: number }; rows: { i: number; miles: number }[]; open?: (i: number) => void }) {
  const shown = rows.slice(0, NEAR_ROWS_DRAWN);
  const atCounty = rows.filter(({ i }) => f.k[i] === KIND.queue && f.pr[i] !== 0).length;
  const queue = rows.filter(({ i }) => f.k[i] === KIND.queue).length;
  const head = ["Miles", "Name", "Kind", "Technology", "Status", "MW", "Date", "Placed at"];
  return (
    <ToolSection title={`Within ${near.miles.toLocaleString("en-US")} miles of ${near.la}, ${near.lo}, nearest first`} id="near"
      note={<>
        <span data-map-near-count="1" data-source={sourceOf(f, "all", "the rows chosen within the distance, each row's own fields")}>{whole(rows.length)}</span> {rows.length === 1 ? "row" : "rows"} of what is chosen{rows.length > shown.length ? <>; the nearest <span data-map-near-shown="1">{whole(shown.length)}</span> are listed, and the totals above count them all</> : null}.
        {atCounty ? <> <span data-map-near-county="1">{whole(atCounty)}</span> of the {whole(queue)} queue positions are measured from their county&apos;s, city&apos;s or town&apos;s point, not their site: a position is listed when that point is within the distance, wherever its site lies in the county, and left out when it is not, however near its site.</> : null}
        <Tip id="map-near-list" label="the figures of this list">{sourceWords(f, "all", "each row's own fields")} The miles are computed in your browser: the great-circle distance on a sphere of 3,958.8 miles from the point to the row&apos;s own point, rounded to a tenth of a mile. A unit&apos;s MW is its nameplate; a queue position&apos;s is what it asks to connect; a datacenter&apos;s is what a story or its operator states. The same project can be a planned unit and a queue position: the map does not match the two, and its totals keep each kind apart.</Tip>
      </>}>
      {shown.length ? (
        <ToolTable caption={`The rows chosen within ${near.miles} miles of the point, nearest first`} minWidth={900} head={head}
          rows={shown.map(({ i, miles }) => {
            const k = f.k[i], mw = f.mw[i], name = f.names[f.n[i]] || "No name in the source";
            return {
              key: String(i),
              cells: [
                <span key="d" data-near-miles={i}>{one(Math.round(miles * 10) / 10)}</span>,
                open ? <button key="n" type="button" className="text-left underline hover:text-accent" onClick={() => open(i)} data-near-name={i}>{name}</button> : <span key="n" data-near-name={i}>{name}</span>,
                <span key="k">{ROW_KIND[k]}</span>,
                <span key="t">{k === KIND.datacenter ? "" : f.techs[f.t[i]].name}</span>,
                <span key="s" data-near-status={i}>{statusWords(f, i)}</span>,
                <span key="m" data-near-mw={i}>{mw === null ? "not stated" : `${one(mw)}${k === KIND.queue ? " requested" : ""}`}</span>,
                <span key="w" data-near-date={i}>{f.d[i] ? `${dateOf(f.d[i])} (${DATE_WORDS[k]})` : "not stated"}</span>,
                <span key="p" data-near-placed={i}>{PLACED_AT[f.pr[i]] ?? "not placed"}</span>,
              ],
            };
          })} />
      ) : (
        <p className="text-sm" data-map-near-none="1">No row chosen lies within {near.miles} miles of the point.</p>
      )}
    </ToolSection>
  );
}

/** Version 1's table (session 16): count and MW by technology group and kind, now of what is chosen. Datacenters have no
 *  technology; they are not in it. */
function ByTechnology({ f, sum, kindOn }: { f: MapFace; sum: ReturnType<typeof totals>; kindOn: (k: number) => boolean }) {
  const kinds = [KIND.operating, KIND.planned, KIND.queue].filter((k) => kindOn(k));
  const rows = f.techs.map((t, ti) => ({ t, cells: kinds.map((k) => sum.byTech[ti][k]) })).filter((r) => r.t.slug !== "datacenter" && r.cells.some((c) => c.rows > 0));
  const head: ReactNode[] = ["Technology group"];
  for (const k of kinds) head.push(<span key={`n${k}`}>{f.kinds[k].name}</span>, <span key={`m${k}`}>{k === KIND.queue ? "MW requested" : "MW"}</span>);
  return (
    <ToolSection title="By technology" id="by-technology"
      note={<>Count and MW of what is chosen, by technology group and kind.<Tip id="map-by-technology" label="the figures of this table">{sourceWords(f, "all", SOURCE_RULE.chosen)} A unit&apos;s MW is its nameplate; a queue position&apos;s is what it asks to connect. Datacenters have no technology and are not in this table.</Tip></>}>
      {rows.length ? (
        <ToolTable caption="Count and MW by technology group and kind, of what is chosen" minWidth={kinds.length > 2 ? 640 : 420} head={head}
          rows={rows.map((r) => ({
            key: r.t.slug,
            cells: [
              <span key="t" className="inline-flex items-center gap-2"><span aria-hidden="true" className="inline-block h-2.5 w-2.5 rounded-full" style={{ background: `var(${COLOR[r.t.slug] ?? "--color-fuel-other"})` }} />{r.t.name}</span>,
              ...r.cells.flatMap((c, j) => [
                <span key={`n${j}`} data-tech-count={`${r.t.slug}|${f.kinds[kinds[j]].slug}`} data-source={srcOf(f, kinds[j])}>{c.rows ? whole(c.rows) : <span className="text-muted">0</span>}</span>,
                <span key={`m${j}`} className="text-muted" data-tech-mw={`${r.t.slug}|${f.kinds[kinds[j]].slug}`} data-source={srcOf(f, kinds[j])}>{c.rows ? whole(c.mw) : ""}</span>,
              ]),
            ],
          }))} />
      ) : (
        <p className="text-sm text-muted" data-tech-none="1">No generating unit or queue position is chosen.</p>
      )}
    </ToolSection>
  );
}
