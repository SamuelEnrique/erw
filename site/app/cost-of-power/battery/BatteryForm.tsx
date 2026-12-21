"use client";
// Session 67: the "Your battery" panel of /cost-of-power/battery. These inputs live in the URL, as on the seller tab.
// The form is a plain GET form (it works without JavaScript); with JavaScript the same address is opened in place, so
// the contract terms typed in the other panel, which live only in this page's memory, are not lost on Show.
// Session 195: the panel no longer holds a fixed O&M and annual debt payments. Scenario A does (Scenarios.tsx), and
// sets the headline; the line under Show says where. An older link's `fom` and `ds` are read as scenario A's.
import { useRouter, useSearchParams } from "next/navigation";
import { SiteLink as Link } from "@/components/SiteLink";
import { Tip } from "@/components/tool/ToolPage";
import { COSTS, DURATIONS, GRIDS, STRATEGIES, debtPerMw, hrefOf, type Inputs, type Strategy } from "@/lib/batterystack";
import { carry } from "@/lib/battery/finance";

const field = "w-full border border-rule bg-white px-2 py-1 text-sm";
/** Session 296 (item 10): one line on each strategy, as the hover says it. */
export const STRATEGY_WORDS: Record<Strategy, string> = {
  foresight: "Perfect foresight: energy at the hourly real-time price and ancillary services at day-ahead prices, all known in advance; optimistic, not a forecast, and not an upper bound (hourly prices, an empty start each day).",
  dayahead: "Day-ahead schedule: the battery is scheduled against day-ahead energy and ancillary prices and paid those prices, with no real-time trading; its offers are assumed to clear.",
};

/** Chain 795 (29 November 2026, the battery audit's finding 7): in ERCOT, above this size the model's regulation awards pass
 * what ERCOT buys in close to half of the hours measured; a line under the size says so, its figures on hover, and no
 * figure of the page moves. The audit measured ERCOT's 4-hour battery under perfect foresight and no other grid. */
export const SIZE_LINE_MW = 500;
export const SIZE_TIP = "The page multiplies one megawatt's revenue by the size, at the posted prices, with no limit on what the market buys. ERCOT buys a fixed quantity of each reserve: in September 2026 its day-ahead plan bought a median of 387 MW of Regulation Up and 393 MW of Regulation Down. Over the 672 hours of that month ERCOT's plan and this page's public file both hold, the 4-hour battery's own awards (perfect foresight) times the size pass ERCOT's whole purchase of Regulation Down in 47 percent of the hours at 500 MW, 79 percent at 1,000 MW and 83 percent at 5,000 MW, and 2.7, 10.8 and 27.0 percent of those hours' revenue is for megawatts ERCOT does not buy; at 100 MW, none. One month of one grid; no figure of the page moves.";

export function BatteryForm({ x, internal = false }: { x: Inputs; internal?: boolean }) {
  const router = useRouter();
  // session 179: the two scenarios live in the address too (Scenarios.tsx); this panel's links and its Show carry them
  const search = useSearchParams().toString();
  // the links name the grid, the duration, the strategy and the size; the costs travel as scenario A's parameters
  const bare: Inputs = { ...x, fom: COSTS[x.dur].fom, ds: Math.round(debtPerMw(x.dur) * x.mw) };
  return (
    <form
      method="get" action="/cost-of-power/battery" className="space-y-4 text-sm"
      onSubmit={(e) => {
        e.preventDefault();
        const f = new FormData(e.currentTarget);
        const q = new URLSearchParams();
        for (const k of ["grid", "dur", "strat", "mw"]) { const v = f.get(k); if (typeof v === "string" && v !== "") q.set(k, v); }
        { const py = new URLSearchParams(window.location.search).get("py"); if (py) q.set("py", py); }   // session 352: Show keeps the price years chosen
        router.push(`/cost-of-power/battery?${q.toString()}${carry(window.location.search, true)}`, { scroll: false });
      }}
    >
      <fieldset>
        <legend className="mb-1 font-semibold">Grid</legend>
        <ul className="space-y-1">
          {GRIDS.map((g) => {
            // session 86: a grid in review is greyed for a visitor, as it was, and open in the internal view
            const open = g.ready || (internal && !!g.review);
            return (
              <li key={g.id}>
                <label className={`flex items-baseline gap-2 ${open ? "" : "text-muted"}`} data-grid={g.id} data-open={open ? "1" : "0"}>
                  <input type="radio" name="grid" value={g.id} defaultChecked={x.grid === g.id} disabled={!open} className="accent-[var(--color-accent)]" />
                  <span>{g.name}</span>
                  {open ? <span className="text-xs text-muted">{g.hub}, from {g.from}{g.review ? "; in review" : ""}</span> : <span className="text-xs">{g.why}</span>}
                </label>
              </li>
            );
          })}
        </ul>
        {/* session 30011 (row BW11 of the value read): the tab prices one hub a grid; where to build is on three other pages */}
        <p className="mt-2 text-xs leading-snug text-muted" data-where-links="1">
          Where in a grid: <Link href="/curtailment/where-when">hubs and zones by hours priced below zero</Link>, <Link href="/congestion">the lines that bind</Link>,{" "}
          <Link href="/storage/places">batteries already built</Link>.
        </p>
        {/* session 208: the "Other grids" table is this one line */}
        <p className="mt-2 text-xs leading-snug text-muted" data-other-grids="1">
          The other five grids, in words only: PJM&apos;s prices are licensed and not held; SPP is built and in review; NYISO&apos;s, ISO-NE&apos;s and MISO&apos;s prices are held, not shown
          (license needed). SPP&apos;s energy prices are on <Link href="/cost-of-power/seller?asset=battery">the seller tab</Link>. No number from a licensed table is shown on this site.
        </p>
      </fieldset>

      {/* session 296 (item 10): one-line hovers on the duration and on each strategy; "perfect foresight" keeps its name */}
      <div>
        <div className="mb-1 font-semibold" id="dur-label">Duration<Tip id="duration" label="the duration">The energy the battery stores, in hours of its rated power: a 4-hour battery stores 4 MWh for each MW and, after the discharge's share of the 86 percent round trip, delivers 3.71 MWh of it from full, so it holds its rated power for 3.71 hours. The model is run at 2, 4 and 8 hours; a longer battery can back a reserve that must be held longer and sell more energy in a day.</Tip></div>
        <div className="grid grid-cols-3 border border-accent" role="group" aria-labelledby="dur-label">
          {DURATIONS.map((d) => (
            <Link key={d} href={`${hrefOf(bare, { dur: d })}${carry(search, d === x.dur)}`} scroll={false} aria-current={x.dur === d ? "true" : undefined} data-duration={d}
              title={`${d} hours: ${d} MWh stored for each MW, ${(d * Math.sqrt(0.86)).toFixed(2)} MWh delivered from full`}
              style={x.dur === d ? { color: "#fff" } : undefined}
              className={`px-2 py-1.5 text-center no-underline ${d !== DURATIONS[0] ? "border-l border-accent" : ""} ${x.dur === d ? "bg-accent font-semibold" : "bg-white text-accent hover:bg-paper"}`}>
              {d} hours
            </Link>
          ))}
        </div>
        <input type="hidden" name="dur" value={x.dur} />
      </div>

      <fieldset>
        <legend className="mb-1 font-semibold">Strategy<Tip id="strategy" label="the strategy">{STRATEGY_WORDS.foresight} {STRATEGY_WORDS.dayahead}</Tip></legend>
        {(Object.keys(STRATEGIES) as Strategy[]).map((s) => (
          <label key={s} className="flex items-baseline gap-2" title={STRATEGY_WORDS[s]}>
            <input type="radio" name="strat" value={s} defaultChecked={x.strat === s} className="accent-[var(--color-accent)]" />
            <span>{STRATEGIES[s]}</span>
          </label>
        ))}
      </fieldset>

      <label className="block"><span className="mb-1 block font-semibold">Size, MW</span>
        <input name="mw" type="number" min={1} max={5000} step="any" autoComplete="off" defaultValue={x.mw} className={field} />
      </label>
      {x.grid === "ercot" && x.mw > SIZE_LINE_MW ? (
        <p className="text-sm" data-size-line={x.mw}>{x.mw.toLocaleString("en-US")} MW sells more regulation than ERCOT buys<Tip id="size" label="what ERCOT buys">{SIZE_TIP}</Tip></p>
      ) : null}
      <div className="flex items-baseline gap-3">
        <button type="submit" className="border border-accent bg-accent px-4 py-1.5 text-white">Show</button>
      </div>
      {/* session 296: the line on the defaults and on scenario A is the box's own (Settings.tsx, data-costs-in-a) */}
    </form>
  );
}
