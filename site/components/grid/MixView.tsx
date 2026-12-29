import { SiteLink } from "@/components/SiteLink";
import { ViewTabs } from "@/components/look";
import { AutoSubmitSelect } from "@/components/AutoSubmit";
import { Legend } from "@/components/StackedArea";
import { HOURLY_FUELS, Hourly, LATEST, MONTHLY, Missing, Monthly, Today } from "@/components/mix/Now";
import { Chips, CleanView, DayView, DuckView, ForecastView, HistoryView, RecordsView, StressView, SupplyView } from "@/components/mix/views";
import { caisoJoinDay, caisoRebuiltDay } from "@/lib/caisoJoin";
import { daysAgo, series } from "@/lib/data";
import { GRIDS, calName, periodOf } from "@/lib/mix2";
import { CLEAN, HISTORY, MIX, PLUS, STRESS } from "@/lib/mixdata";
import { ALL_GRIDS, FACTORS, MAX_GRIDS, NO_GRID_CHOICE, SEASON_NAMES, VIEWS, filtered, gridUse, hrefOf, toggled, type Choice } from "@/lib/mixpage";
import { GRID_CHOICES, gridHref } from "@/lib/gridtool";   // chain 800, session 13094 (LA40): GRID_CHOICES
import { Tip } from "@/components/tool/ToolPage";   // session 13094 (LA40)
import { BAS, STATES } from "@/lib/regions";
import { attempt } from "@/lib/supabase";
import { internalRequest } from "@/lib/internalview";   // chain 800, session 13060 (row LA28): the held grids' chips and options
import { HELD_GRID } from "@/lib/reviewer";
import { groupsFor } from "@/lib/reviewerfuels";   // chain 800, session 13090 (LA15, LA18)

// Session 133: the energy mix, one page at one address. It holds what /mix (session 18), /mix/v2 (94), /mix/clean (122)
// and /mix/stress (123) showed, as views of this page (those addresses redirect here: next.config.ts; their pages are
// kept, unrouted, under app/_retired), and the views the session added. The original page is the first view, with its
// filters and hover as they were. The whole state is in the address. No method stands on the page face: it is in
// docs/methods/generation_mix_hourly.md.
// Session 168: "Select grids" stands on every view (lib/mixpage.ts gridUse). The seven views that had it compare the
// grids chosen as before; "Now and by state" and "Wind and solar forecasts" open with every grid, as they did, and draw
// only the grids chosen once some are; "Since 2001" is by state, so its control is greyed and its hover says why.
// Session 237: this file was app/mix/page.tsx. /mix redirects to the Mix view of the Grid tool (/grid, next.config.ts),
// which draws this page whole (MixView): its nine views, its controls and its numbers as they were, at addresses
// under the tool's own (lib/mixpage.ts base). "How clean, and when" is the tool's Clean view (MixClean).

const METHOD = "/data/methods/generation_mix_hourly";

async function Controls({ c }: { c: Choice }) {
  const use = gridUse(c.view);
  // chain 800, session 13060 (the laptop's audit row LA28): the held grids' chips, names and addresses, are left out on
  // the server for any request but the internal view's (they were in a reviewer's page source, hidden by CSS only)
  const grids = (await internalRequest()) ? GRIDS : GRIDS.filter((g) => !HELD_GRID.test(g.slug));
  const every = c.shown.length === ALL_GRIDS.length;
  const first = c.grids[0];
  const years = (() => {
    if (c.view === "clean") return Object.keys(CLEAN[first].years).sort();
    if (c.view === "stress") return Object.keys(STRESS[first].years).sort();
    if (c.view === "supply") return Object.keys(PLUS[first].availability).sort();
    if (c.view === "records") return Object.keys(PLUS[first].records).filter((y) => y !== "all").sort();
    return Object.keys(MIX[first].years).sort();
  })();
  const period = c.period ?? MIX[first].upto;
  const py = period.slice(0, 4);
  const allYears = Array.from({ length: Number(MIX[first].upto.slice(0, 4)) - 2018 }, (_, i) => String(2019 + i));
  return (
    // chain 800 (the Grid's look B, session 13041): the view's choices in one fog panel with a rule-colored edge, as the
    // look parts' InputPanel draws one; the chips themselves are as they were (the reviewer's CSS keys on data-chip)
    <div className="mb-6 grid gap-2 border border-rule bg-paper p-3" data-controls="1" role="group" aria-label="Choose what the view draws">
      {use === "compare" ? (
        <Chips label="Select grids" items={grids.map((g) => { const on = c.grids.includes(g.slug); const full = !on && c.grids.length >= MAX_GRIDS;
          return { key: g.slug, label: g.name, on, off: full, title: full ? `Up to ${MAX_GRIDS} grids at once: take one off first.` : on && c.grids.length === 1 ? "The last grid stays." : undefined, href: hrefOf(c, { grids: toggled(c.grids, g.slug) }) }; })} />
      ) : use === "filter" ? (
        <Chips label="Select grids" items={grids.map((g) => { const on = c.shown.includes(g.slug);
          return { key: g.slug, label: g.name, on, title: every ? `Show ${g.name} alone.` : on && c.shown.length === 1 ? "Show every grid again." : undefined, href: hrefOf(c, { shown: filtered(c.shown, g.slug) }) }; })} />
      ) : (
        <Chips label="Select grids" items={grids.map((g) => ({ key: g.slug, label: g.name, on: false, off: true, title: NO_GRID_CHOICE, href: "" }))} />
      )}
      {c.view === "day" ? (
        <>
          <Chips label="Year" items={allYears.map((y) => ({ key: y, label: y, on: py === y, href: hrefOf(c, { period: period.length === 7 && periodOf(MIX[first], `${y}-${period.slice(5)}`) ? `${y}-${period.slice(5)}` : y }) }))} />
          <Chips label="Month" items={[{ key: "year", label: "Whole year", on: period.length === 4, off: !MIX[first].years[py], title: MIX[first].years[py] ? undefined : `${py} is not written for ${GRIDS.find((g) => g.slug === first)!.name}: more than one of its months is missing.`, href: hrefOf(c, { period: py }) },
            ...Array.from({ length: 12 }, (_, i) => { const m = `${py}-${String(i + 1).padStart(2, "0")}`; const held = c.grids.some((g) => MIX[g].months[m]);
              return { key: m, label: calName(m.slice(5)).slice(0, 3), on: period === m, off: !held, title: held ? calName(m.slice(5)) : `${calName(m.slice(5))} ${py} is not held for the grids chosen.`, href: hrefOf(c, { period: m }) }; })]} />
        </>
      ) : null}
      {c.view === "duck" ? <Chips label="Month" items={Array.from({ length: 12 }, (_, i) => { const m = String(i + 1).padStart(2, "0"); return { key: m, label: calName(m).slice(0, 3), title: calName(m), on: (c.cal ?? "04") === m, href: hrefOf(c, { cal: m }) }; })} /> : null}
      {["records", "clean", "stress", "supply"].includes(c.view) || (c.view === "duck" && c.grids.length > 1)
        ? <Chips label="Year" items={years.map((y) => ({ key: y, label: y, on: c.year === y, href: hrefOf(c, { year: y }) }))} /> : null}
      {c.view === "supply" ? <Chips label="Season" items={SEASON_NAMES.map(([k, label]) => ({ key: k, label, on: c.season === k, href: hrefOf(c, { season: k }) }))} /> : null}
      {c.view === "day" || c.view === "duck" ? (
        <>
          <Chips label="Scale" items={[{ key: "mw", label: "MW", on: c.norm === "mw", href: hrefOf(c, { norm: "mw" }) }, { key: "peak", label: "Share of peak", on: c.norm === "peak", title: "Each grid's MW as a percent of the highest hour of its average-day demand in the period, so small grids compare with large ones.", href: hrefOf(c, { norm: "peak" }) }]} />
          <Chips label="Add factors" items={FACTORS.map(([k, label]) => ({ key: k, label, on: c.factor === k, href: hrefOf(c, { factor: k }) }))} />
        </>
      ) : null}
      {c.view === "forecast" ? <Chips label="Source" items={(["wind", "solar"] as const).map((s) => ({ key: s, label: s === "wind" ? "Wind" : "Solar", on: c.src === s, href: hrefOf(c, { src: s }) }))} /> : null}
      {c.view === "history" ? (
        <>
          <Chips label="Select states" items={Object.keys(STATES).filter((s) => HISTORY.states[s]).map((s) => { const on = c.states.includes(s); const full = !on && c.states.length >= MAX_GRIDS;
            return { key: s, label: s, on, off: full, title: full ? `${STATES[s]}. Up to ${MAX_GRIDS} at once: take one off first.` : STATES[s], href: hrefOf(c, { states: toggled(c.states, s) }) }; })} />
          <Chips label="Scale" items={[{ key: "mw", label: "Million MWh", on: c.norm === "mw", href: hrefOf(c, { norm: "mw" }) }, { key: "peak", label: "Share of generation", on: c.norm === "peak", href: hrefOf(c, { norm: "peak" }) }]} />
        </>
      ) : null}
    </div>
  );
}

/** Session 168: the EIA-930 balancing authority of each grid of "Select grids" (lib/regions.ts BAS). */
const GRID_BA: Record<string, string> = { ercot: "erco", caiso: "ciso", pjm: "pjm", miso: "miso", spp: "swpp", nyiso: "nyis", isone: "isne" };

async function NowView({ c }: { c: Choice }) {
  // session 168: with every grid on (as the view opens) the operator list chooses the one drawn, as before; once grids
  // are chosen above, each of them is drawn, in the list's order, and the list gives way to the choice
  const chosen = c.shown.length < ALL_GRIDS.length ? BAS.filter((b) => c.shown.some((g) => GRID_BA[g] === b.code)) : null;
  const bas = chosen ?? [BAS.find((b) => b.code === c.ba) ?? BAS[0]];
  const ba = bas[0];
  const st = c.state && c.state in STATES ? c.state : "US";
  const table = "eia930_all_generation";
  const [reads, monthly] = await Promise.all([
    Promise.all(bas.map((b) => Promise.all([attempt(() => series(LATEST, { entity: b.entity })), attempt(() => series(table, { entity: b.entity, since: daysAgo(9) }))]))),
    attempt(() => series(MONTHLY, { entity: `eia:${st}` })),
  ]);
  // session 118: EIA-930's generation for California is the series the faults register calls changed; it is not drawn
  // chain 1010 (ECO-02): the views beside this one are CAISO's own data from the join only; before it they draw EIA's file
  const caiso = `EIA's hourly generation series for California changed on ${caisoJoinDay()} and is not drawn. The views beside this one draw California's mix from CAISO's own data from that day, and from EIA's file before it for most months, where natural gas reads too high from ${caisoRebuiltDay()}: the average day says so beside its chart.`;
  const failed = (reason: string) => <Missing why={`The table could not be read just now: ${reason}`} words="working on it" />;
  const h2 = "mb-2 border-b border-accent pb-0.5 font-serif text-lg text-accent";
  // chain 800, session 13090 (LA15, LA18): a reviewer's legend, bars, layers and state groups carry no storage group
  const reviewer = !(await internalRequest());
  return (
    <>
      <form method="get" className="mb-6 flex flex-wrap items-end gap-4" data-now-form="1">
        {c.base ? <><input type="hidden" name="view" value="mix" />{chosen ? <input type="hidden" name="grid" value={c.base.grid} /> : null}</> : null}
        {chosen ? (
          <>
            <input type="hidden" name="grids" value={c.shown.join(",")} />
            <span className="flex flex-col text-xs text-muted" data-now-grids={c.shown.join(",")}>Grid operator (hourly)
              <span className="mt-1 cursor-help border border-rule/60 px-2 py-1 text-sm" title="The grids chosen above are drawn; choose every grid again to use this list.">{chosen.map((b) => b.label).join(", ")}</span></span>
          </>
        ) : <AutoSubmitSelect name="ba" label="Grid operator (hourly)" value={ba.code} options={((await internalRequest()) ? BAS : BAS.filter((b) => !HELD_GRID.test(b.code))).map((b) => ({ value: b.code, label: b.label }))} />}
        <AutoSubmitSelect name="state" label="State (monthly)" value={st} options={Object.entries(STATES).map(([k, v]) => ({ value: k, label: v }))} />
        <button type="submit" className="border border-rule bg-panel px-3 py-1 text-sm">Show</button>
      </form>
      {bas.map((b, i) => {
        const [latest, hourly] = reads[i];
        const withheld = b.code === "ciso";
        return (
          <div key={b.code} data-now-ba={b.code}>
            <section id={i ? `today-${b.code}` : "today"} className="mb-8">
              {/* session 5501 (Grid faults row 6): the heading said "today so far" over 2026-11-13 on 14 November; EIA publishes
                  fuel data a day or more after the hour, so the day shown is the latest EIA has published, its date in the line */}
              <h2 className={h2}>{b.label}: the latest day EIA has published, so far</h2>
              {withheld ? <Missing why={caiso} words="not drawn" /> : latest.ok ? <Today rows={latest.data} label={b.label} reviewer={reviewer} /> : failed(latest.reason)}
            </section>
            <section id={i ? `hourly-${b.code}` : "hourly"} className="mb-8">
              <h2 className={h2}>{b.label}: hourly mix, last 7 days</h2>
              <Legend items={groupsFor(HOURLY_FUELS, reviewer).map((f) => ({ key: f.key, label: f.label, color: `var(--color-fuel-${f.key})` }))} />
              {withheld ? <Missing why={caiso} words="not drawn" /> : hourly.ok ? <Hourly rows={hourly.data} table={table} label={b.label} reviewer={reviewer} /> : failed(hourly.reason)}
            </section>
          </div>
        );
      })}
      <section id="monthly" className="mb-8">
        <h2 className={h2}>{STATES[st]}: monthly mix since 2001</h2>
        {monthly.ok ? <Monthly rows={monthly.data} st={st} reviewer={reviewer} /> : failed(monthly.reason)}
      </section>
    </>
  );
}

/** Session 237: the energy mix page, whole, as the Mix view of the Grid tool. */
/** Chain 800, session 13094 (the laptop's audit row LA40): on the Lower 48, a view drawn by grid names the grids it
 *  opens on in its title, where a paragraph above the mix said it; the paragraph's words are the title's hover tip. */
function ByGridTitle({ c }: { c: Choice }) {
  if (c.base?.grid !== "us48" || c.view === "now" || c.view === "history") return null;
  const names = c.grids.map((s) => GRID_CHOICES.find((g) => g.slug === s)?.label ?? s).join(", ");
  return (
    <span className="block font-sans text-base text-ink" data-mix-by-grid={c.grids.join(",")}>
      {names} (the Lower 48 is not a grid of this view)
      <Tip label="the grids drawn" id="mix-by-grid">This view is by grid, and the Lower 48 is not one of its grids: it opens on ERCOT. Choose grids below, or a grid above.</Tip>
    </span>
  );
}

export async function MixView({ c }: { c: Choice }) {
  const reviewer = !(await internalRequest());   // chain 800, session 13090 (LA12 to LA14, LA18): handed to the views
  return (
    // chain 800 (the Grid's look B, session 13041): no box inside the page's sheet (a rule above it); the mix's nine views
    // as the look parts' ViewTabs, in place of nine boxed links with a cardinal fill: the same addresses and data-view marks
    <div className="border-t border-rule pt-4 text-ink" data-mix={c.view}>
      <header className="mb-3 flex flex-wrap items-baseline justify-between gap-x-6 gap-y-1">
        <h2 className="font-serif text-3xl text-accent">Energy mix<ByGridTitle c={c} /></h2>
        <p className="text-xs text-muted"><SiteLink href={METHOD}>Method, sources and gaps</SiteLink></p>
      </header>
      <div className="mb-4" data-views="1">
        <ViewTabs label="Views of the mix" current={c.view} tabs={VIEWS.map(([k, label]) => ({ key: k, label, href: k === "clean" && c.base ? gridHref(c.base.grid, "clean") : hrefOf(c, { view: k }) }))} />
      </div>
      <Controls c={c} />
      {c.view === "now" ? <NowView c={c} /> : null}
      {c.view === "day" ? <DayView c={c} reviewer={reviewer} /> : null}
      {c.view === "duck" ? <DuckView c={c} /> : null}
      {c.view === "records" ? <RecordsView c={c} /> : null}
      {c.view === "clean" ? <CleanView c={c} reviewer={reviewer} /> : null}
      {c.view === "stress" ? <StressView c={c} reviewer={reviewer} /> : null}
      {c.view === "supply" ? <SupplyView c={c} reviewer={reviewer} /> : null}
      {c.view === "forecast" ? <ForecastView c={c} /> : null}
      {c.view === "history" ? <HistoryView c={c} /> : null}
    </div>
  );
}

/** Session 237: "How clean, and when" (the mix page's view, /mix/clean until session 133), as the Clean view draws it. */
export async function MixClean({ c }: { c: Choice }) {
  const reviewer = !(await internalRequest());   // chain 800, session 13090 (LA12)
  return (
    // chain 800 (session 13041): no box inside the page's sheet, as MixView
    <div className="border-t border-rule pt-4 text-ink" data-mix="clean">
      <header className="mb-3 flex flex-wrap items-baseline justify-between gap-x-6 gap-y-1">
        <h2 className="font-serif text-3xl text-accent">How clean, and when</h2>
        <p className="text-xs text-muted"><SiteLink href={METHOD}>Method, sources and gaps</SiteLink></p>
      </header>
      <Controls c={c} />
      <CleanView c={c} reviewer={reviewer} />
    </div>
  );
}
