// Session 4211 (chain 239): the forecast page's fields and its address, for the server (the first draw) and the client
// (the panel). A scenario is held as numbers (ScenarioState's Values): technology and state as their place in TECHS and
// STATES, a switch as 0 or 1, and NaN for a field the reader has not set, which then follows its default for the
// technology and state in view (so a new state brings its own capital cost, capacity factor and tax rates). The address
// carries only what the reader set: scenario A under plain names, B under the same names after "b", and view=b.
import windTax from "@/data/forecast/jedi_wind_property_tax.json";
import { STATES, TECHS, stateName } from "./impact";
import { capexDefault, cfDefault, defaults, ilrDefault, omDefault, solarOmShare, type Inputs, type Params, type TechKey } from "./forecast";
import { DC_FIELDS, DC_IX, dcClamp } from "./dcui";

export type Values = Record<string, number>;
export type Both = { a: Values; b: Values; view: "a" | "b" };
export type Group = "project" | "spending" | "taxes" | "output" | "value";
export const GROUPS: { key: Group; title: string; open: boolean }[] = [
  { key: "project", title: "Project", open: true },
  { key: "spending", title: "Spending in the state", open: false },
  { key: "taxes", title: "Taxes", open: false },
  { key: "output", title: "Output and fuel", open: false },
  { key: "value", title: "Present value", open: true },
];
export type FieldDef = {
  key: keyof Inputs; label: string; unit: string; min: number; max: number; whole: boolean; group: Group;
  /** a list instead of a number */
  options?: (P: Params) => { value: number; label: string }[];
  /** whether the field means anything for this technology and state (otherwise it is not drawn) */
  applies?: (tech: TechKey, state: string, P: Params) => boolean;
  /** the source of its default, said in the field's hover tip */
  source: (tech: TechKey, state: string, P: Params) => string;
  /** chain 1010, IMP-07: the documents a publisher's figure in the hover was typed from, drawn as links after the words */
  links?: (tech: TechKey, state: string, P: Params) => { href: string; text: string }[];
  /** a field whose default is "not given" may be emptied back to it */
  nullable?: boolean;
};

export const STATE_LIST = STATES.filter(([k]) => k !== "us");
// chain 740: "datacenter" is the fifth technology, after the four JEDI plants (lib/dcui.ts, DC_IX)
const techIx = (k: string) => (k === "datacenter" ? DC_IX : TECHS.findIndex((t) => t.key === k));
const stateIx = (k: string) => STATE_LIST.findIndex(([s]) => s === k);
export const techOfIx = (i: number): TechKey => (TECHS[i] ?? TECHS[0]).key;
/** the technology's name in the address: a plant's key, or "datacenter" */
export const techNameOfIx = (i: number): string => (i === DC_IX ? "datacenter" : techOfIx(i));
export const stateOfIx = (i: number): string => (STATE_LIST[i] ?? STATE_LIST[0])[0];
const n = (v: number, d = 0) => v.toLocaleString("en-US", { maximumFractionDigits: d });
/** session 10822: the EIA study a technology's capital cost case comes from (biopower's from AEO2020, the rest AEO2025) */
const aeo = (t: TechKey, P: Params) => ((P.eiaCapex.technologies[t] as unknown as { source_url?: string }).source_url ?? "").includes("AEO2020") ? "AEO2020" : "AEO2025";
/** session 10822: the CSP trough's defaults are not EIA's (no EIA study holds a trough): NREL's reference plant and JEDI's model */
const TROUGH = {
  mw: "JEDI's trough plant, 100 MW with 6 hours of thermal storage, the size of NREL's parabolic trough reference plant (103 MW net with 6.3 hours; NREL/TP-550-47605, 2010). EIA's capital cost studies hold no trough.",
  capex: "NREL's parabolic trough reference plant (NREL/TP-550-47605, 2010): USD 9,861 a kW net, overnight, in second-quarter 2009 dollars, converted to 2025 by the GDP price index; one national figure, no state adjustment. Excludes owner's costs, sales tax and financing.",
  build: "JEDI's trough model counts its construction in one year: 1 year.",
  life: "NREL's reference plant \"is designed with an expected life of 30 years\" (NREL/TP-550-47605, 2010).",
};

/** session 4218: the words of each exemption read from a statute (site/data/forecast/sales_exemptions.json quotes them) */
const EXEMPT_WORDS: Record<string, string> = {
  "mn:land_based_wind": "Minnesota Statutes 297A.68, subd. 12, exempts wind energy conversion systems used as an electric power source and the materials to build them: 100 percent.",
  "ia:land_based_wind": "Iowa Code 423.3(54) exempts wind energy conversion property and the materials to build it: 100 percent.",
  "tx:land_based_wind": "Texas: the Comptroller applies the manufacturing exemption (Tax Code 151.318) to equipment that generates electricity, such as wind turbines and solar modules, but not to every item of a facility (its letter rulings); the exempt share is not held, so the default is 0 and this sales tax is an upper bound before that exemption.",
  "tx:utility_pv": "Texas: the Comptroller applies the manufacturing exemption (Tax Code 151.318) to equipment that generates electricity, such as wind turbines and solar modules, but not to every item of a facility (its letter rulings); the exempt share is not held, so the default is 0 and this sales tax is an upper bound before that exemption.",
  "tx:natural_gas": "Texas: the Comptroller applies the manufacturing exemption (Tax Code 151.318) to equipment that generates electricity, such as wind turbines and solar modules, but not to every item of a facility (its letter rulings); the exempt share is not held, so the default is 0 and this sales tax is an upper bound before that exemption.",
  "ne:land_based_wind": "Nebraska's exemption for community-based energy development projects (Revised Statutes 77-2704.57) was repealed by Laws 2026, LB901, operative 1 July 2026 (the Legislature's page, read 13 November 2026): none (0).",
  "ne:utility_pv": "Nebraska's exemption for community-based energy development projects (Revised Statutes 77-2704.57) was repealed by Laws 2026, LB901, operative 1 July 2026 (the Legislature's page, read 13 November 2026): none (0).",
  "nd:utility_pv": "North Dakota Century Code 57-39.2-04.2 exempts the production equipment and every other purchase for building a power plant, which includes any non-coal, non-wind generating facility of 100 kW or more selling its power: 100 percent.",
  "nd:natural_gas": "North Dakota Century Code 57-39.2-04.2 exempts the production equipment and every other purchase for building a power plant, which includes any non-coal, non-wind generating facility of 100 kW or more selling its power: 100 percent.",
  "nd:geothermal": "North Dakota Century Code 57-39.2-04.2 exempts the production equipment and every other purchase for building a power plant, which includes any non-coal, non-wind generating facility of 100 kW or more selling its power: 100 percent.",
  "nd:biopower": "North Dakota Century Code 57-39.2-04.2 exempts the production equipment and every other purchase for building a power plant, which includes any non-coal, non-wind generating facility of 100 kW or more selling its power: 100 percent.",
  "nd:csp_trough": "North Dakota Century Code 57-39.2-04.2 exempts the production equipment and every other purchase for building a power plant, which includes any non-coal, non-wind generating facility of 100 kW or more selling its power: 100 percent.",
  "nd:land_based_wind": "North Dakota Century Code 57-39.2-04.2 counts a wind facility only if it was completed before 1 January 2017: a new wind plant has no exemption (0).",
  "ia:utility_pv": "Iowa Code 423.3(90) exempts solar energy equipment, equipment primarily used to collect and convert solar radiation or carry it to a point of use: the modules and inverters, 67.2 percent of the tax on JEDI's materials and equipment. Racking and wiring are not named.",
};

/** Chain 1010, IMP-03 (29 December 2026): the words under a plant's sales tax figure where the state exempts generating
 *  equipment and the page holds no exempt share for it (Texas, by its words above), while the exemption field stands at
 *  0: the figure is before that exemption. `tip` is the state's words, for the hover. A typed share takes the words away. */
export function salesBefore(tech: TechKey, state: string, exempt: number): { words: string; tip: string } | null {
  const tip = EXEMPT_WORDS[`${state}:${tech}`];
  if (exempt !== 0 || !tip || !tip.includes("upper bound before that exemption")) return null;
  return { words: `before ${stateName(state)}'s exemption of generating equipment`, tip };
}

/** Chain 1010, IMP-02 (29 December 2026): the states whose property tax JEDI's land-based wind model spends by default,
 *  counted from the model's own defaults (jedi_wind_property_tax.json, the 50 states; the District of Columbia has none
 *  and is not a state). A wind plant's operating jobs hold the jobs that spending supports in the first group only. */
export function windPropertyTax(state?: string): { withTax: number; none: number; words: string; here: string; quote: string; url: string } {
  const all = Object.entries(windTax.states as Record<string, { name: string; local_taxes_by: string | null }>);
  const states = all.filter(([k]) => k !== "DC");
  const withTax = states.filter(([, v]) => v.local_taxes_by).length, none = states.length - withTax;
  const mine = state ? all.find(([k]) => k === state.toUpperCase()) : undefined;
  const here = !mine ? "" : mine[0] === "DC" ? "The model has none for the District of Columbia."
    : `${mine[1].name} is one of the ${mine[1].local_taxes_by ? withTax : none}.`;
  return { withTax, none, here, quote: windTax.quote, url: windTax.source_url,
    words: `In ${withTax} states the model also counts jobs from spending a property tax, in ${none} it counts none, so do not compare states.` };
}

/** fault 7: a statute's capacity or production tax is held for this technology and state (Iowa's valuation is optional, so
 *  the reader's own rate stays offered there) */
export const statuteHeld = (t: TechKey, s: string, P: Params) =>
  (P.property.states[s]?.rules ?? []).some((r) => r.technologies.includes(t) && r.kind !== "note" && !(r.kind === "valuation" && r.requires === "option") && r.kind !== "exempt_years" && r.kind !== "capacity_option" && r.kind !== "own_exempt" && !r.adds_to_property);

export const FIELDS: FieldDef[] = [
  { key: "tech", label: "Technology", unit: "", min: 0, max: DC_IX, whole: true, group: "project",
    options: () => TECHS.map((t, i) => ({ value: i, label: t.label })).concat([{ value: DC_IX, label: "Datacenter" }]),
    source: () => "Each plant is NLR's own JEDI model of that kind of plant, read for every state (nlr_jedi_multipliers). NLR publishes no JEDI model for battery storage, nor for datacenters: a datacenter's jobs and investment come from announced projects' own documents, its wages from Census County Business Patterns, its taxes from the state's statutes where read." },
  { key: "state", label: "State", unit: "", min: 0, max: STATE_LIST.length - 1, whole: true, group: "project",
    options: () => STATE_LIST.map(([, name], i) => ({ value: i, label: name })),
    source: () => "JEDI's multipliers, the tax rules and the default costs are each the state's own." },
  { key: "mw", label: "Size", unit: "MW", min: 1, max: 10000, whole: false, group: "project",
    source: (t, _s, P) => t === "csp_trough" ? TROUGH.mw : `EIA's case size for this technology, ${n(P.eiaCapex.technologies[t].case_mw)} MW (capital cost study for ${aeo(t, P)}, case ${(P.eiaCapex.technologies[t] as unknown as { case: number }).case}).${t === "utility_pv" ? " MW of AC." : ""}` },
  { key: "capex", label: "Capital cost", unit: "USD/kW, 2025", min: 100, max: 20000, whole: false, group: "project",
    source: (t, s, P) => {
      if (t === "csp_trough") return TROUGH.capex;
      const d = capexDefault(P, t, s);
      const y = P.eiaCapex.technologies[t].dollar_year;
      return d.from === "state"
        ? `EIA's overnight cost in this state (${d.cities.join(", ")}${d.cities.length > 1 ? ": their mean" : ""}), ${y} dollars converted to 2025 by the GDP price index. Capital cost study for ${aeo(t, P)}, Appendix A. Excludes sales tax and financing.`
        : `EIA gives no figure for this technology in this state: its base case, ${y} dollars converted to 2025 by the GDP price index. Capital cost study for ${aeo(t, P)}.`;
    } },
  { key: "start", label: "First construction year", unit: "", min: 2026, max: 2060, whole: true, group: "project",
    source: () => "The first full calendar year from today. Every dollar is a 2025 dollar whatever the year." },
  { key: "build", label: "Construction", unit: "years", min: 1, max: 10, whole: true, group: "project",
    source: (t, _s, P) => t === "csp_trough" ? TROUGH.build : `EIA's plant construction time for this technology, ${P.eiaCapex.technologies[t].construction_months} months, in whole years.` },
  { key: "life", label: "Operation", unit: "years", min: 1, max: 60, whole: true, group: "project",
    source: (t, _s, P) => t === "csp_trough" ? TROUGH.life : `EIA's operating life for this technology, ${P.eiaCapex.technologies[t].operating_life_years} years (capital cost study for ${aeo(t, P)}).` },
  { key: "local", label: "Local content", unit: "% of JEDI's", min: 0, max: 200, whole: true, group: "spending",
    source: () => "JEDI's default share of each line of spending bought in the state. 100 is JEDI's own; a project's spending plan moves it." },
  { key: "om", label: "Operating spending", unit: "% of JEDI's", min: 0, max: 300, whole: true, group: "spending",
    // session 11412 (changes since the audits, /impact finding 2): the years follow each model's dollars (the CSP trough's are 2009)
    source: (t, _s, P) => `JEDI's default operating and maintenance spending, in this model's ${P.jediCosts.technologies[t]?.dollar_year ?? "own"} dollars (JEDI's models' costs are of 2009 to 2017). 100 is JEDI's own.`
      // chain 1010, IMP-07: solar's default is EIA's later running cost, the land lease taken out, over the model's own
      + (t === "utility_pv" && P.solarOm ? ` Default ${omDefault(P, t)}: EIA's running cost without the land lease, ${Math.round(100 * solarOmShare(P))} percent of the model's ${P.solarOm.jedi.dollar_year} figure. EIA's capital cost study for ${aeo(t, P)} puts a ${P.solarOm.eia.mw_ac} MW plant's fixed operation and maintenance at USD ${P.solarOm.eia.fixed_om_usd_per_year.toLocaleString("en-US")} a year, of which USD ${P.solarOm.eia.land_lease_usd_per_year.toLocaleString("en-US")} is the land lease, which pays a landowner and hires nobody; the model's own figure is USD ${P.solarOm.jedi.om_usd_per_kw_dc} a kW of DC nameplate. Both are taken per kW DC (EIA's case has ${P.solarOm.eia.dc_ac_ratio} kW DC a kW AC) in the same year's dollars.` : ""),
    links: (t, _s, P) => t === "utility_pv" && P.solarOm?.eia.url && P.solarOm.jedi.url ? [
      { href: P.solarOm.eia.url, text: `EIA, capital cost study for ${aeo(t, P)}, Table 16-2` }, { href: P.solarOm.jedi.url, text: "NLR, JEDI Photovoltaics Model" }] : [] },
  { key: "sales", label: "Sales tax rate", unit: "%", min: 0, max: 15, whole: false, group: "taxes",
    source: () => "The state's rate plus its population-weighted average local rate, midyear 2026. Tax Foundation (CC BY-NC 4.0)." },
  { key: "taxable", label: "Taxable share of spending", unit: "%", min: 0, max: 100, whole: false, group: "taxes", nullable: true,
    source: (t) => t === "geothermal" ? "JEDI's geothermal model holds no sales tax line: no share is held." : t === "coal" ? "JEDI's coal model computes no sales tax: its facility and equipment purchases, as a share of its default cost (828 of 1,815 million dollars)." : t === "biopower" ? "JEDI's biopower model computes no sales tax: its equipment purchases, as a share of its default cost (93.1 of 187.1 million dollars)." : "JEDI's own base for sales tax, its materials and equipment purchases, as a share of its cost before tax." },
  { key: "exempt", label: "Sales tax exemption", unit: "% of the tax", min: 0, max: 100, whole: false, group: "taxes",
    source: (t, s, P) => (P.exemptions?.states[s]?.[t]?.tip ?? EXEMPT_WORDS[`${s}:${t}`] ?? (P.exemptions?.states[s]?.[t] ? "The state's statute exempts these purchases." : "No exemption of this state for this technology has been read: 0, so the sales tax is before exemptions.")) },
  { key: "iaval", label: "Local option by ordinance or agreement", unit: "", min: 0, max: 1, whole: true, group: "taxes",
    options: () => [{ value: 0, label: "No" }, { value: 1, label: "Yes" }],
    // session 4293: wherever a rule of the state and technology needs the local option, with that rule's words
    applies: (t, s, P) => (P.property.states[s]?.rules ?? []).some((r) => r.technologies.includes(t) && r.requires === "option"),
    source: (t, s, P) => (P.property.states[s]?.rules ?? []).find((r) => r.technologies.includes(t) && r.requires === "option")?.option_tip
      ?? "No local option is held for this state and technology." },
  { key: "optrate", label: "Fee in lieu", unit: "USD per MW a year", min: 0, max: 20000, whole: false, group: "taxes", nullable: true,
    applies: (t, s, P) => (P.property.states[s]?.rules ?? []).some((r) => r.technologies.includes(t) && r.kind === "capacity_option"),
    source: (t, s, P) => (P.property.states[s]?.rules ?? []).find((r) => r.technologies.includes(t) && r.kind === "capacity_option")?.rate_tip
      ?? "The statute's range." },
  { key: "levy", label: "Local levy", unit: "USD per 1,000", min: 0, max: 200, whole: false, group: "taxes", nullable: true,
    applies: (t, s, P) => (P.property.states[s]?.rules ?? []).some((r) => r.kind === "valuation" && r.technologies.includes(t)),
    source: (t, s, P) => (P.property.states[s]?.rules ?? []).find((r) => r.kind === "valuation" && r.technologies.includes(t))?.levy_words
      ?? "No statewide figure is held: the county's consolidated levy, in dollars per 1,000 of taxable value." },
  { key: "own", label: "Property tax, effective rate", unit: "% of cost", min: 0, max: 10, whole: false, group: "taxes", nullable: true, applies: (t, s, P) => !statuteHeld(t, s, P),
    // fault 16: where a statute is held but leaves years or the choice open (Iowa's valuation, Kansas's exemption, Oregon's
    // agreement), the rate covers those years, not "no statute"
    // session 4293: the words come from the rule (its own_tip), so every state's reads the same way
    source: (t, s, P) => {
      const rules = (P.property.states[s]?.rules ?? []).filter((r) => r.technologies.includes(t));
      return rules.find((r) => r.own_tip)?.own_tip
        ?? (rules.some((r) => r.kind === "note") ? `${rules.find((r) => r.kind === "note")!.tip} A rate typed here is the reader's own, applied to the capital cost as it falls.`
          : rules.length ? "The state's statute leaves some years or cases open (without the local option, or after an exemption or an agreement ends): a rate typed here is the reader's own for those years, applied to the capital cost as it falls."
          : "No statute is held for this state and technology: a rate typed here is the reader's own, applied to the capital cost as it falls.");
    } },
  { key: "ownyears", label: "Taxable value falls to 0 over", unit: "years", min: 1, max: 60, whole: true, group: "taxes", nullable: true, applies: (t, s, P) => !statuteHeld(t, s, P),
    source: () => "The reader's own: the years over which the taxable value falls in a straight line." },
  { key: "cf", label: "Capacity factor", unit: "ratio", min: 0.01, max: 1, whole: false, group: "output",
    applies: (t) => t !== "geothermal",
    source: (t, s, P) => {
      if (t === "natural_gas") return "JEDI's default for its gas plant, 0.65. It sets the fuel the plant burns.";
      if (t === "coal") return `JEDI's default for its coal plant, ${P.coal?.capacity_factor ?? "not held"} (its workbook's ProjectData). It sets the MWh a production or kWh tax falls on; the coal burned is not modelled.`;
      if (t === "biopower") return `JEDI's default for its biopower plant, ${P.biopower?.capacity_factor ?? "not held"} (its workbook's ProjectData). It sets the MWh a production or kWh tax falls on; the biomass burned is not modelled.`;
      // session 11412 (changes since the audits, /impact finding 4): the figure the field holds and uses (rounded to 4
      // places, as defaults() rounds it), and that one site's sun stands for every state
      if (t === "csp_trough") return P.csp_trough ? `JEDI's default for its trough plant, ${Math.round(P.csp_trough.capacity_factor * 1e4) / 1e4} (${P.csp_trough.capacity_factor} in its workbook's ProjectData, for the saved project's California site at 7.65 kWh a square metre a day of direct sun). The same figure in every state: where the direct sun is weaker a trough makes fewer MWh than this. It sets the MWh a production or kWh tax falls on.` : "JEDI's default for its trough plant, not held.";
      const d = cfDefault(P, t, s);
      const c = P.capacity[t as "land_based_wind" | "utility_pv"];
      return d.from === "state"
        ? `The median of ${c.states[s].plants} plants in this state (${t === "land_based_wind" ? "2025, built 2019 to 2024; LBNL and EIA-860" : "2024 AC, built 2019 to 2023; LBNL"}). It sets the production taxes.`
        : `The national median of ${c.us.plants} plants (fewer than 3 in this state). It sets the production taxes.`;
    } },
  { key: "ilr", label: "Loading ratio", unit: "DC over AC", min: 1, max: 2, whole: false, group: "output",
    applies: (t) => t === "utility_pv",
    source: (_t, s, P) => { const d = ilrDefault(P, s); return d.from === "state" ? "The median plant in this state, built 2019 to 2023 (LBNL). JEDI counts PV in MW of DC." : "The national median plant, built 2019 to 2023 (LBNL). JEDI counts PV in MW of DC."; } },
  { key: "heat", label: "Heat rate", unit: "Btu/kWh", min: 5000, max: 15000, whole: true, group: "output",
    applies: (t) => t === "natural_gas",
    source: () => "EIA's combined cycle (2x2x1) heat rate, higher heating value. Capital cost study for AEO2025, case 5." },
  { key: "instate", label: "Fuel produced in the state", unit: "%", min: 0, max: 100, whole: false, group: "output",
    applies: (t) => t === "natural_gas",
    source: () => "JEDI's gas model saves 0. Severance is the wells' tax: it applies only to the share produced in the state, where the state's rule is held (Texas, Louisiana, New Mexico). New Mexico's is with its district production tax (ad valorem) at the statewide average, 0.88 percent of value: Legislative Finance Committee, Severance Taxes and the Permanent Fund, 6 October 2022, page 3." },
  { key: "gasprice", label: "Gas price", unit: "USD/MMBtu, 2025", min: 0.5, max: 30, whole: false, group: "output", nullable: true,
    applies: (t) => t === "natural_gas",
    source: () => "The mean Henry Hub spot price of 2025's twelve months, EIA's Short-Term Energy Outlook." },
  { key: "rate", label: "Discount rate, real", unit: "%", min: 0, max: 20, whole: false, group: "value",
    source: () => "OMB Circular A-94's base case for benefit-cost analysis, 7 percent real. Its Appendix C gives 2.0 percent for 30-year Treasury borrowing (2026), the rate for cost-effectiveness analysis." },
];
export const FIELD = Object.fromEntries(FIELDS.map((f) => [f.key, f])) as Record<string, FieldDef>;

/** The address name of a field: tech, state, mw, cost (USD/kW; old /impact links' capex was a percent and is dropped), ... */
const NAME: Partial<Record<keyof Inputs, string>> = { capex: "cost" };
export const param = (k: string, view: "a" | "b") => `${view === "b" ? "b" : ""}${NAME[k as keyof Inputs] ?? k}`;
const PARAMS = new Set(FIELDS.flatMap((f) => [param(f.key, "a"), param(f.key, "b")]).concat(["view", "capex", "abate", "proj", "bproj"])
  .concat(DC_FIELDS.flatMap((f) => [f.name, `b${f.name}`]), ["dcproj", "bdcproj"]));
export const dropParam = (name: string) => PARAMS.has(name);

/** A scenario's values from the address (NaN for every field not given; technology and state always given). */
export function parse(q: Record<string, string | undefined>): Both {
  const one = (view: "a" | "b", base?: Values): Values => {
    const v: Values = {};
    for (const f of FIELDS) {
      const raw = q[param(f.key, view)];
      let x = raw === undefined || raw === "" ? NaN : f.key === "tech" ? techIx(raw) : f.key === "state" ? stateIx(raw) : Number(raw);
      if (!Number.isFinite(x) || x < 0 && (f.key === "tech" || f.key === "state")) x = NaN;
      if (Number.isFinite(x)) x = clampTo(f, x);
      v[f.key] = x;
    }
    // chain 740: the datacenter's fields, under names of their own (lib/dcui.ts)
    for (const f of DC_FIELDS) {
      const raw = q[view === "b" ? `b${f.name}` : f.name];
      const x = raw === undefined || raw === "" ? NaN : Number(raw);
      v[f.name] = Number.isFinite(x) ? dcClamp(f, x) : NaN;
    }
    if (!Number.isFinite(v.tech)) v.tech = base ? base.tech : techIx("land_based_wind");
    if (!Number.isFinite(v.state)) v.state = base ? base.state : stateIx("tx");
    return v;
  };
  const a = one("a");
  return { a, b: one("b", a), view: q.view === "b" ? "b" : "a" };
}
export function clampTo(f: FieldDef, x: number): number {
  const y = Math.min(f.max, Math.max(f.min, x));
  return f.whole ? Math.round(y) : y;
}
/** The address parameters of a state: only what the reader set */
export function query(s: Both): [string, string][] {
  const out: [string, string][] = [];
  for (const view of ["a", "b"] as const) {
    const v = s[view];
    for (const f of FIELDS) {
      const x = v[f.key];
      if (!Number.isFinite(x)) continue;
      if (f.key === "tech") { if (view === "a" ? x !== techIx("land_based_wind") : x !== s.a.tech) out.push([param("tech", view), techNameOfIx(x)]); continue; }
      if (f.key === "state") { if (view === "a" ? x !== stateIx("tx") : x !== s.a.state) out.push([param("state", view), stateOfIx(x)]); continue; }
      out.push([param(f.key, view), String(x)]);
    }
    for (const f of DC_FIELDS) {
      const x = v[f.name];
      if (Number.isFinite(x)) out.push([view === "b" ? `b${f.name}` : f.name, String(x)]);
    }
  }
  if (s.view === "b") out.push(["view", "b"]);
  return out;
}
/** The model's inputs: each field the reader set, else its default for the technology and state */
export function resolve(P: Params, v: Values): Inputs {
  const tech = techOfIx(v.tech), state = stateOfIx(v.state);
  const d = defaults(P, tech, state);
  const x = { ...d } as Record<string, unknown>;
  for (const f of FIELDS) {
    if (f.key === "tech" || f.key === "state") continue;
    const val = v[f.key];
    if (Number.isFinite(val)) x[f.key] = f.key === "iaval" ? val === 1 : val;
  }
  return x as Inputs;
}

/** Session 4216: the planned project of each scenario, held as its place in the page's list (Values.proj, NaN for none)
 *  and written in the address by its id (proj, bproj), so a link names the project, not a place in a list. */
export function withProjects(s: Both, q: Record<string, string | undefined>, ids: string[], dcIds: string[] = [],
  dcFigs: { mw: number | null; invest: number | null; perm: number | null; cons: number | null; opwage?: number | null;
    split?: { bld: number; eq: number; land: number } | null }[] = []): Both {
  const at = (v: string | undefined) => (v ? ids.indexOf(v) : -1);
  const a = at(q.proj), b = at(q.bproj);
  // chain 740: an announced datacenter picked in the left box (dcproj, bdcproj), by its row id
  const dc = (v: string | undefined) => (v ? dcIds.indexOf(v) : -1);
  const da = dc(q.dcproj), db = dc(q.bdcproj);
  // session 10821 (window F's I5): an address naming a project without its figures takes the project's figures, as a
  // pick in the left box does; a figure the address gives is kept
  const figs = (j: number, pre: string): Record<string, number> => {
    const f = j >= 0 ? dcFigs[j] : undefined;
    if (!f) return {};
    const out: Record<string, number> = {};
    const put = (k: string, val: number | null) => { const given = q[`${pre}${k}`]; if (val !== null && (given === undefined || given === "")) out[k] = val; };
    put("dmw", f.mw); put("invest", f.invest); put("perm", f.perm); put("cons", f.cons);
    // decision 28: the document's annual wage and split of the spending, where it states them
    put("opwage", f.opwage ?? null);
    if (f.split) { put("bld", f.split.bld); put("eq", f.split.eq); put("land", f.split.land); }
    return out;
  };
  return { ...s, a: { ...s.a, ...figs(da, ""), proj: a >= 0 ? a : NaN, dcproj: da >= 0 ? da : NaN },
    b: { ...s.b, ...figs(db, "b"), proj: b >= 0 ? b : NaN, dcproj: db >= 0 ? db : NaN } };
}
export function queryWithProjects(s: Both, ids: string[], dcIds: string[] = []): [string, string][] {
  const out = query(s);
  for (const view of ["a", "b"] as const) {
    const i = s[view].proj;
    if (Number.isFinite(i) && ids[i]) out.push([view === "b" ? "bproj" : "proj", ids[i]]);
    const j = s[view].dcproj;
    if (Number.isFinite(j) && dcIds[j]) out.push([view === "b" ? "bdcproj" : "dcproj", dcIds[j]]);
  }
  return out;
}
