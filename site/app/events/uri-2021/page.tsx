import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { AskErcotLink } from "@/components/AskErcotLink";
import { EventStudy } from "@/components/EventStudy";
import { EventDecisions } from "../Decisions";
import { WholeCountrySection, type PageProps } from "../WholeCountry";
import { SiteLink as Link } from "@/components/SiteLink";  // session 67: every link passes the release gate
import { Cite } from "@/components/Cite";
import { LineChart, type Line } from "@/components/LineChart";
import { NoData } from "@/components/NoData";
import { Num } from "@/components/Num";
import { Section } from "@/components/Section";
import { series, type SeriesRow } from "@/lib/data";
import { shown } from "@/lib/format";
import { attempt } from "@/lib/supabase";
import { Tip } from "@/components/tool/ToolPage";
import { URI_NEAR_CAP } from "@/lib/eventstudy";
import { uriOrderWords } from "@/lib/uristorm";
import { TIER_LABEL, TIER_TITLE } from "@/lib/tiers";

// Session 36B: Historical Event Analyzer v0, Winter Storm Uri in ERCOT. Every number is a row of event_window_daily
// (derived: docs/methods/events.md), which holds ERCOT's operating days 2021-02-07 to 2021-02-24 and the same calendar
// days of 2019 and 2020. The page picks rows (the highest, the lowest) and draws them; it computes no value.
export const metadata: Metadata = { title: "Winter Storm Uri, ERCOT, February 2021" };
export const revalidate = 3600;

const T = "event_window_daily";
const METHOD = "/data/methods/events";
const EIA_URL = "https://www.eia.gov/todayinenergy/detail.php?id=46836";
// Session 10225 (chain 710, the events audit, finding 8): from 16 to 18 February 2021 the hub's daily mean real-time
// price stood within 0.6 percent of the day's highest 15-minute price (8,970.14 against 9,000.85; 9,002.04 against
// 9,051.55; 8,989.10 against 9,006.13): the price sat at the market's ceiling, so its figures and the event study's
// price estimate (+2,293.84 USD/MWh a day) measure the ceiling as much as scarcity. Words only; no figure moves
// (docs/reviews/events-model-audit-2026-11-26.md). The count of intervals at the cap, and the cap with EIA's document:
// entry 122, decided by chain 795 on 29 November 2026 (URI_NEAR_CAP in lib/eventstudy.ts).
const CEILING_WORDS = "On 16 to 18 February the hub's daily mean real-time price stood within one percent of the day's highest 15-minute price: the price hardly moved for three days, held at the market's ceiling (the price cap of USD 9,000 per MWh, below). A price at a ceiling is set by the ceiling, not by what buyers would have paid, so the price figures here, and the price's estimate further down, measure the ceiling's reach as much as the scarcity.";
const YEARS = [
  { y: "2021", label: "2021 (Uri)", color: "accent" },
  { y: "2020", label: "2020", color: "var(--color-fuel-gas)" },
  { y: "2019", label: "2019", color: "muted" },
];

function Tier() {
  return (
    <Link href="/data/standard" title={TIER_TITLE.derived} className="ml-1 border border-rule px-1 text-[10px] uppercase tracking-wide text-muted no-underline">
      {TIER_LABEL.derived}
    </Link>
  );
}

const N = ({ r, u }: { r?: SeriesRow; u?: string }) =>
  r ? <Num check={`series|${T}|${r.entity}|${r.variable}|${r.ts_utc}|uri_2021`} raw={r.value} unit={u}>{shown(r.value)}</Num> : <span className="text-muted">not held</span>;
const day = (r?: SeriesRow) => (r ? r.ts_utc.slice(0, 10) : "");

/** The three years of one variable on the 2021 calendar, so the days line up. */
function lines(rows: SeriesRow[], variable: string): Line[] {
  return YEARS.map(({ y, label, color }) => ({
    label,
    color,
    points: rows
      .filter((r) => r.variable === variable && r.ts_utc.startsWith(y))
      .sort((a, b) => a.ts_utc.localeCompare(b.ts_utc))
      .map((r) => ({ t: Date.parse(`2021${r.ts_utc.slice(4)}`) / 1000, v: r.value })),
  }));
}

function pick(rows: SeriesRow[], variable: string, years: string[], how: "max" | "min"): SeriesRow | undefined {
  const xs = rows.filter((r) => r.variable === variable && years.includes(r.ts_utc.slice(0, 4)));
  if (!xs.length) return undefined;
  return xs.reduce((a, b) => (how === "max" ? (b.value > a.value ? b : a) : b.value < a.value ? b : a));
}

// Chain 1010 (ECO-10, 29 December 2026): the day of the largest shortfall beside its weekday. Uri's baseline is the same
// calendar day of 2019 and 2020, which is another day of the week; the same weekday is the day 364 and 728 days before
// (the rule of every later event page). This is the one value the page computes: the day's net generation less the mean
// of those two days, three rows of the table it already reads. Nothing is typed: the weekdays are the dates' own.
const weekday = (d: string) => new Date(`${d}T00:00:00Z`).toLocaleDateString("en-GB", { weekday: "long", timeZone: "UTC" });
const daysBefore = (d: string, n: number) => new Date(Date.parse(`${d}T00:00:00Z`) - n * 86_400_000).toISOString().slice(0, 10);

function sameWeekday(rows: SeriesRow[], short: SeriesRow | undefined, baseYears: string[]) {
  if (!short) return null;
  const d = short.ts_utc.slice(0, 10);
  const net = (x: string) => rows.find((r) => r.entity === short.entity && r.variable === "net_generation_mwh" && r.ts_utc.slice(0, 10) === x)?.value;
  const same = [364, 728].map((n) => daysBefore(d, n));
  const [a, b, c] = [net(d), net(same[0]), net(same[1])].map((v) => (v == null ? NaN : Number(v)));
  const base = baseYears.map((y) => weekday(`${y}${d.slice(4)}`));
  if (![a, b, c].every(Number.isFinite) || base.length !== 2 || base.every((w) => w === weekday(d))) return null;
  return { on: weekday(d), base, same, gap: a - (b + c) / 2 };
}

export default async function Uri({ searchParams }: PageProps = {}) {
  const got = await attempt(() => series(T, { event: "uri_2021" })); // session 36C: the table holds other events too
  const rows = got.ok ? got.data : [];
  const ev = ["2021"], base = ["2019", "2020"];
  const rtPeak = pick(rows, "rt_max", ev, "max"), rtBase = pick(rows, "rt_max", base, "max");
  const lowDemand = pick(rows, "demand_min_mw", ev, "min");
  const low15 = rows.find((r) => r.variable === "demand_min_mw" && r.ts_utc.slice(0, 10) === "2021-02-15");
  const fall = pick(rows, "net_generation_mwh_day_change", ev, "min");
  const short = pick(rows, "net_generation_mwh_vs_baseline", ev, "min");
  const wk = sameWeekday(rows, short, base);
  const ciPeak = pick(rows, "intensity_generation", ev, "max");
  const chart = (variable: string, unit: string, aria: string) => <LineChart lines={lines(rows, variable)} unit={unit} height={240} x="minute" ariaLabel={aria} />;
  return (
    <Brand>
    <div>
      <p className="mb-1 text-xs text-muted"><Link href="/events">Events</Link> / Winter Storm Uri</p>
      <h1 className="mb-1 text-3xl">Winter Storm Uri: ERCOT, February 2021</h1>
      <AskErcotLink context={{ view: "/events/uri-2021", title: "Winter Storm Uri", settings: { grid: "ERCOT", event: "uri_2021", period: "2021-02-07 to 2021-02-24" } }} />
      <div className="mb-5 max-w-3xl text-sm">
        <p className="mb-2">
          In February 2021 extreme winter weather disrupted energy supply and demand, particularly in Texas, and ERCOT began implementing rotating
          outages at midnight on February 15 (<a href={EIA_URL}>EIA, Today in Energy</a>). This page sets ERCOT&apos;s prices, the demand it served, its
          net generation and the carbon intensity of that generation over the operating days 2021-02-07 to 2021-02-24 against the same calendar days
          of 2019 and 2020.
        </p>
        <p className="text-muted">
          Demand here is demand served. During the rotating outages, customers whose power was cut used nothing, so demand served is less than what
          Texans would have used. Days are ERCOT operating days (Central time).{" "}
          <span data-uri-ceiling="1">{CEILING_WORDS}</span>{" "}
          {/* chain 1010, TEA-04: why it was held there, from the hub's own hours (lib/uristorm.ts) */}
          <span data-uri-order="1">{uriOrderWords()}</span> <Link href={METHOD}>Method</Link>.
        </p>
      </div>
      {!got.ok || !rows.length ? (
        <NoData what="the event window" reason={got.ok ? `${T} returned no rows` : got.reason} />
      ) : (
        <>
          <Section title="Price: ERCOT hub average, real-time" aside={<Tier />}>
            {chart("rt_mean", "USD/MWh", "ERCOT hub average real-time price, daily mean, February 7 to 24 of 2019, 2020 and 2021")}
            <p className="mt-1 text-sm">
              Highest 15-minute real-time price: <N r={rtPeak} u=" USD/MWh" /> on {day(rtPeak)}; the highest on the same days of 2019 and 2020 was{" "}
              <N r={rtBase} u=" USD/MWh" /> ({day(rtBase)}).
            </p>
            {/* entry 122, decided by chain 795 on 29 November 2026: the price held at its cap, with EIA's document */}
            <p className="mt-1 text-sm" data-uri-near-cap={URI_NEAR_CAP.intervals}>
              The hub average stood at or above USD {URI_NEAR_CAP.threshold.toLocaleString("en-US")} per MWh in {URI_NEAR_CAP.intervals} fifteen-minute intervals, about{" "}
              {Math.round(URI_NEAR_CAP.hours)} hours, from 15 to 19 February; EIA says prices were &quot;at or near the ${URI_NEAR_CAP.cap.toLocaleString("en-US")}/MWh ERCOT price cap for approximately {URI_NEAR_CAP.eiaHours} hours&quot;{" "}
              (<a href={URI_NEAR_CAP.eiaUrl}>EIA, Today in Energy, 7 May 2021</a>)<Tip id="uri-near-cap" label="the intervals at the cap"><span data-uri-near-cap-tip="1">Counted in
              ercot_all_hub_prices_history, ERCOT&apos;s 15-minute real-time settlement point price at HB_HUBAVG, by UTC day: {Object.entries(URI_NEAR_CAP.byDay).map(([d, n]) => `${Number(d.slice(8))} February ${n}`).join(", ")}.
              The cap was USD {URI_NEAR_CAP.cap.toLocaleString("en-US")} per MWh (the same EIA document). EIA&apos;s hours and this count differ with the series and the line drawn: this
              one counts every interval in which the hub average stood at or above USD {URI_NEAR_CAP.threshold.toLocaleString("en-US")}. Sources: ERCOT, real-time settlement point prices, as the warehouse holds them; EIA.</span></Tip>.
            </p>
            <Cite tables={[T]} note="Daily mean of ERCOT's 15-minute real-time settlement point price at the hub average (HB_HUBAVG), from ercot_all_hub_prices_history" />
          </Section>

          <Section title="Demand served" aside={<Tier />}>
            {chart("demand_mwh", "MWh", "ERCOT demand served per day, February 7 to 24 of 2019, 2020 and 2021")}
            <p className="mt-1 text-sm">
              Lowest hour of demand served in the window: <N r={lowDemand} u=" MW" /> on {day(lowDemand)}, after the storm. On 2021-02-15, the
              first day of rotating outages, the lowest hour was <N r={low15} u=" MW" />.
            </p>
            <Cite tables={[T]} note="EIA-930 hourly demand of ERCO, summed per operating day; demand served, not what customers wanted" />
          </Section>

          <Section title="Net generation" aside={<Tier />}>
            {chart("net_generation_mwh", "MWh", "ERCOT net generation per day, February 7 to 24 of 2019, 2020 and 2021")}
            <p className="mt-1 text-sm">
              Largest day-to-day fall: <N r={fall} u=" MWh" /> on {day(fall)}. Largest shortfall against the 2019 and 2020 average for the same day:{" "}
              <N r={short} u=" MWh" /> on {day(short)}; during the outages net generation stayed above that average.
              {wk ? (
                <>
                  {" "}
                  <span data-uri-weekday={wk.same.join(",")}>
                    It fell on a {wk.on}, set against a {wk.base[0]} and a {wk.base[1]}. Against the {wk.on}s of those years{" "}
                    {wk.gap < 0 ? <>the gap is {shown(Math.abs(wk.gap))} MWh</> : "there is no shortfall"}.
                  </span>
                </>
              ) : null}
            </p>
            <Cite tables={[T]} note="EIA-930 hourly net generation of ERCO, summed per operating day; the fall is the day minus the day before, the shortfall the day minus the mean of 2019 and 2020; the gap against the same weekday is the day minus the mean of the days 364 and 728 days before it" />
          </Section>

          <Section title="Carbon intensity of generation" aside={<Tier />}>
            {chart("intensity_generation", "kg CO2/MWh", "ERCOT carbon intensity of generation per day, February 7 to 24 of 2019, 2020 and 2021")}
            <p className="mt-1 text-sm">
              Highest daily carbon intensity in 2021&apos;s window: <N r={ciPeak} u=" kg CO2 per MWh generated" />, on {day(ciPeak)}.
            </p>
            <Cite tables={[T]} note="EIA's CO2 estimates for ERCO (eia930_all_emissions) over its net generation, per operating day" />
          </Section>
        </>
      )}
      {/* session 47: the event study */}
      <EventStudy event="uri_2021" grids={["eia930:ERCO"]} primary="eia930:ERCO" price />
      {/* session 7531: the page's decisions (Decisions.tsx), each with its default and source on hover */}
      {/* session 8410 (chain 503): EIA's thirteen regions across the event, from the data machine's file (WholeCountry.tsx) */}
      <WholeCountrySection event="uri_2021" path="/events/uri-2021" first="TEX" searchParams={searchParams}
        firstWhy="Texas is drawn first: the page above is about ERCOT, the one balancing authority of EIA's Texas region." />
      <EventDecisions event="uri_2021" />
    </div>
    </Brand>
  );
}
