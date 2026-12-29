import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import { TableDownloads } from "@/components/tool/TableDownloads";
import { SourceLine, Tip, ToolHeader, ToolPage } from "@/components/tool/ToolPage";
import { NOT_MODELED, TABLE, TAX_TABLE } from "@/lib/impact";
import { pack, type Row } from "@/lib/forecast";
import { dcParams, dcProjectList, gasSeverance, groupPlanned, params, plannedLeftOut } from "@/lib/forecastdata";
import { parse, withProjects } from "@/lib/forecastui";
import { HOURLY, attempt, rest } from "@/lib/supabase";
import { Forecast } from "./Forecast";

// Session 4213 (chain 239, the owner's prompt of 13 November 2026): /impact becomes the forecast tool, "Local impact"
// (the name is a ruling for Samuel with that default). Session 347's page answered three questions for one project in
// one year from NLR's JEDI models; this page keeps its source (nlr_jedi_multipliers, read whole once) and its per-state
// view, and adds the years: construction and operating jobs and earnings, property tax by the state's statute where
// one is held, sales and use tax, state income tax, severance on a gas plant's in-state fuel, and present values, for
// two scenarios side by side (app/impact/Forecast.tsx; lib/forecast.ts; docs/methods/forecast.md, internal and never
// linked from here). The first draw is the address's scenarios, computed on the server, so every figure carries its
// check key in the HTML; every change after it is computed in the browser and sends no request.
export const metadata: Metadata = { title: "Local impact" };
export const dynamic = "force-dynamic";

export default async function Impact({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const sp = await searchParams;
  const q = Object.fromEntries(Object.entries(sp).map(([k, v]) => [k, typeof v === "string" ? v : undefined]));
  const start = parse(q);
  const read = await attempt(() => rest<Row>("series", { select: "entity,variable,ts_utc,value", table_name: `eq.${TABLE}`, variable: "in.(jobs,earnings,output)", order: "entity,variable" }, HOURLY));
  const P = params();
  // session 4216: the planned projects of the left box's list (EIA-860M's planned generators in energy_projects); a failed
  // read leaves the list out and nothing else
  // chain 1010, IMP-08: each generator's own technology is read too, so the list can leave out offshore wind and the gas
  // plants with no combined cycle generator (lib/forecast.ts, plannedPlants) and say how many it left out
  const planned = await attempt(() => rest<{ entity_id: string; name: string | null; capacity_mw: number | null; tech: string | null; technology: string | null; state: string | null; county: string | null; date: string | null }>("entities", {
    select: "entity_id,name,capacity_mw,tech:extra->>technology_group,technology:extra->>technology,state:extra->>state,county:extra->>county,date:extra->>date",
    table_name: "eq.energy_projects", "extra->>kind": "eq.planned", "extra->>technology_group": "in.(wind,solar,natural_gas,geothermal)", order: "entity_id" }, HOURLY, 10_000));
  const list = planned.ok ? groupPlanned(planned.data) : [];
  const leftOut = planned.ok ? plannedLeftOut(planned.data) : [];
  // chain 740: the datacenter (lib/dcimpact.ts): its parameters and the announced projects of the left box
  const P2 = dcParams();
  const dcList = dcProjectList();
  return (
    <Brand noUsage>
      <ToolPage>
        <ToolHeader
          title="Local impact"
          crumb="Economics"
          lead={<>Jobs, earnings and state and local taxes of a wind, solar (photovoltaic or concentrating), gas, geothermal, coal or biomass plant or a datacenter, year by year from its construction to the end of its operation, with their present value: two scenarios side by side.<Tip id="lead" label="the tool">For a plant, jobs, earnings and output are NLR&apos;s JEDI models read for every state. For a datacenter, which no JEDI model covers, the jobs and investment come from announced projects&apos; own documents and the wages from Census County Business Patterns; its supply chain and induced effects are held only in Virginia, Georgia and Minnesota (each state&apos;s own published study), so in every other state its jobs, earnings and income tax are on site only, and the table says so. Property tax follows the state&apos;s statute where the ERW holds one (each state's rule, or the reason none is held, in the property tax row's hover); sales and income tax follow the 2026 rates; severance follows the rules of the severance calculator. Every dollar is a 2025 dollar. Gross effects (for a plant, of an input-output model): what the project adds, not net of what the land, money and workers would otherwise have done. {NOT_MODELED.why}</Tip></>}
        />
        {!read.ok ? (
          <p className="border border-rule bg-paper px-3 py-2 text-sm" role="status">The table could not be read, so no number is shown: {read.reason}</p>
        ) : (
          <Forecast P={P} P2={P2} dcList={dcList} jedi={pack(read.data)} start={withProjects(start, q, list.map((p) => p.id), dcList.map((p) => p.id), dcList)} rules={gasSeverance()} planned={list} leftOut={leftOut} />
        )}
        <div className="mt-10">
          <TableDownloads tables={[TABLE]} />
          <p className="mt-1 text-xs text-muted" data-tax-download="held"><code className="font-mono">{TAX_TABLE}</code> is held for review and not offered for download: its publishers&apos; terms are not read yet (<Link href="/data">Data and methods</Link>).</p>
          <SourceLine tables={[TABLE, TAX_TABLE, "lbnl_wind_capacity_factors", "lbnl_solar_projects", "eia860_plants_annual", "eia_steo_forecasts"]}
            note={<>Jobs, earnings and output from the National Laboratory of the Rockies (NLR, formerly NREL), <a href="https://www.nlr.gov/analysis/jedi/models" rel="noopener">JEDI models</a>, their own formulas evaluated by the ERW for each state; credit U.S. Department of Energy (DOE)/NLR/ALLIANCE. NLR&apos;s terms: &ldquo;The user is granted the right, without any fee or cost, to use or copy the Data, provided that this entire notice appears in all copies of the Data&rdquo; (<a href="https://www.nlr.gov/disclaimer" rel="noopener">the notice</a>); the Data are provided as is. Capital cost, construction time, life and heat rate: <a href="https://www.eia.gov/analysis/studies/powerplants/capitalcost/pdf/capital_cost_AEO2025.pdf" rel="noopener">EIA&apos;s capital cost study for AEO2025</a>; for biopower, <a href="https://www.eia.gov/analysis/studies/powerplants/capitalcost/pdf/capital_cost_AEO2020.pdf" rel="noopener">EIA&apos;s study for AEO2020</a> (case 13, 2019 dollars); for the concentrating solar trough, the cost and life of <a href="https://docs.nlr.gov/docs/fy10osti/47605.pdf" rel="noopener">NREL&apos;s parabolic trough reference plant</a> (NREL/TP-550-47605, 2010) and JEDI&apos;s one construction year. Price index: BEA&apos;s GDP implicit price deflator, as EIA&apos;s Short-Term Energy Outlook carries it. Sales and income tax rates: <a href="https://taxfoundation.org/data/all/state/2026-sales-tax-rates-midyear/" rel="noopener">Tax Foundation, 2026</a> (CC BY-NC 4.0). Property tax and sales tax exemptions: each state's and DC's statutes and revenue departments' guidance, cited in each figure's hover; where no figure could be read, the hover says why. Severance: the pages the <Link href="/severance">severance calculator</Link> cites. Discount rate: OMB Circular A-94. A datacenter&apos;s figures rest on other sources, each linked from its field&apos;s hover: the announced projects&apos; own documents (opened from the list), Census County Business Patterns 2023 for the wages, JLARC&apos;s Data Centers in Virginia 2024 for the spending split and the equipment cycle, the supply chain and induced ratios of JLARC (Virginia) and the Carl Vinson Institute of Government (Georgia and Minnesota), and each state&apos;s statute or agency for its exemption, property and electricity rules.</>} />
        </div>
      </ToolPage>
    </Brand>
  );
}
