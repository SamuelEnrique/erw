// Energy Research Warehouse (ERW) site, session 7709; decided by chain 795 on 29 November 2026 (ranked entry 101).
// California's growth with the batteries' charging (the table's own demand) and beside it without, for the windows
// CAISO's own data holds (lib/explore/demandgrowth.ts chargingWindows). Drawn on the CAISO view only. A window that
// cannot be read is said so; no figure is filled. The words under the table say what retail sales support and what they
// do not: replication/demand_growth/california_charging.py computes them (tests/test_alt_demand_growth_1.py).
import { Tip, ToolSection, ToolTable } from "@/components/tool/ToolPage";
import { BASE, monthName, type Charging } from "@/lib/explore/demandgrowth";
// chain 1010 (ECO-01): every whole year without the charging, from the site's copy of the demand growth table and the
// batteries' charging by whole year (CAISO's own supply by fuel from June 2018), by the demand page's own function
import growthJson from "@/data/demand_growth.json";
import chargingJson from "@/data/demand_growth_charging.json";
import { CHARGING_AREA, lessChargingYears, signed, type ChargingFile, type DemandFile } from "@/lib/demandgrowth";

const growthFile = growthJson as unknown as DemandFile, chargingFile = chargingJson as unknown as ChargingFile;
const YEARS = lessChargingYears(growthFile, growthFile.areas[CHARGING_AREA], chargingFile);

const two = (x: number) => `${x > 0 ? "+" : ""}${x.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
const whole = (x: number) => Math.round(x).toLocaleString("en-US");
const span = (w: Charging) => (w.months.length === 1 ? `${monthName(w.months[0])} ${w.year}` : `${monthName(w.months[0])} to ${monthName(w.months[w.months.length - 1])} ${w.year}`);

export function CaliforniaCharging({ windows, unread }: { windows: Charging[]; unread: string | null }) {
  return (
    <ToolSection title="California: growth with and without the batteries' charging"
      note={<>EIA&apos;s demand counts what California&apos;s batteries draw when they charge; the last column takes the charging off. The page&apos;s headline stays the table&apos;s, charging counted.
        <Tip id="demand-growth-charging" label="how the charging is taken off"><span data-charging-tip="1">A month&apos;s charging is, on that month&apos;s average day by CAISO&apos;s own data (shoulder_hours_monthly,
        the batteries&apos; output by local hour), the hours below zero summed, sign turned, over 24: MW on average. A window is the mean of its months, each weighted by its days, against the same months of {BASE};
        the charging is taken off the newer year only ({BASE}&apos;s is not held: the fleet was 186 MW at the end of {BASE}). The months&apos; table of CAISO&apos;s own data starts later than EIA&apos;s (its first month is the first month of the first window below). The whole years under it read CAISO&apos;s hourly supply by fuel, held from June 2018,
        and take each year&apos;s charging off that year and {BASE}&apos;s off {BASE}.
        Source: EIA Form EIA-930 (eia930_demand_growth); CAISO, Today&apos;s Outlook, supply by fuel (shoulder_hours_monthly); docs/methods/demand_growth.md.</span></Tip></>}>
      {unread !== null ? <p className="text-sm" role="status" data-charging="unread">CAISO&apos;s own data could not be read, so no growth without the charging is shown: {unread}</p>
        : windows.length === 0 ? <p className="text-sm" role="status" data-charging="none">No window of months is held by both EIA&apos;s demand and CAISO&apos;s own data.</p> : (
        <ToolTable caption={`California's growth since ${BASE}, with and without the batteries' charging`} minWidth={560}
          head={["Months", `${BASE}, MW`, "Then, MW", "Charging, MW", "Growth, percent", "Less the charging, percent"]}
          rows={windows.map((w) => ({
            key: String(w.year),
            cells: [<span key="s" data-charging-window={w.year}>{span(w)}</span>, whole(w.base), whole(w.eia), whole(w.charging),
              <span key="g" data-charging-growth={w.year}>{two(w.growthPct)}</span>, <span key="l" data-charging-less={w.year}>{two(w.lessChargingPct)}</span>],
          }))} />
      )}
      {YEARS.length ? (
        <div className="mt-4" data-charging-years={YEARS.length}>
          <ToolTable caption={`California's growth since ${BASE} by whole year, with and without the batteries' charging`} minWidth={560}
            head={["Year", `${BASE}, MW`, "The year, MW", "Charging, MW", "Growth, percent", "Less the charging, percent"]}
            rows={YEARS.map((y) => ({
              key: y.year,
              cells: [<span key="y" data-charging-year={y.year}>{y.year}</span>, whole(y.base), whole(y.demand), whole(y.charging),
                <span key="g" data-charging-year-growth={y.year}>{y.growthPct === undefined ? "not held" : signed(y.growthPct)}</span>, <span key="l" data-charging-year-less={y.year}>{signed(y.lessPct)}</span>],
            }))} />
          <p className="mt-2 max-w-3xl text-sm text-muted" data-charging-years-note="1">
            Each whole year the table holds. The charging is the mean of the batteries&apos; hours below zero in CAISO&apos;s own supply by fuel over the hours of the year that are held
            ({whole(chargingFile.years[YEARS[YEARS.length - 1].year].hours)} of {whole(chargingFile.years[YEARS[YEARS.length - 1].year].hours_in_year)} in {YEARS[YEARS.length - 1].year}); {BASE}&apos;s own
            ({whole(YEARS[0].baseCharging)} MW) is taken off {BASE}. Nothing is filled.
          </p>
        </div>
      ) : null}
      <p className="mt-2 max-w-3xl text-sm" data-charging-sales="1">
        California&apos;s retail sales agree with the first window and not with the second. From June to December 2025 they fell 2.28 percent on the same months of {BASE}, as demand less the charging fell (-3.60 percent).
        From January to August 2026 they fell 2.90 percent, while demand less the charging rose 2.05 percent over those months.
        <Tip id="demand-growth-charging-sales" label="where the retail sales come from"><span>Retail sales to all customers in California (EIA, Form EIA-861M, eia_retail_sales_monthly as held on 5 November 2026, to August 2026; public domain), each window&apos;s months summed, against the same months of {BASE}.
        Sales are billed to customers, leave out line losses and are the state&apos;s, not the balancing authority&apos;s. Computed in replication/demand_growth/california_charging.py; docs/methods/demand_growth.md, &quot;California: the batteries&apos; charging inside EIA&apos;s demand&quot;.</span></Tip>
      </p>
    </ToolSection>
  );
}
