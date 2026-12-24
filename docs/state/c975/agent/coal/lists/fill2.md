# Fill 2: US coal power plants and the orders that keep them open (United States)

Write `C:\Users\Shared\Documents\erw-c975\docs\state\c975\agent\coal\lists\fill2.json`. Follow `docs/state/c975/fill_instructions.md` and the form at the top of `warehouse/thesis/fill.py`. Its head: key `coal`, niche `US coal power plants and the orders that keep them open`, geography `United States`.

**The question:** How much coal power capacity is still in operation in the US, and how hard is it being run?

**The niche:** The coal-fired power plants that still run in the United States, the companies that own, fuel and service them, and the federal and state orders, rule changes and owner decisions that keep units open past the retirement dates once set for them.

**Left out:** metallurgical coal and coal exports; coal power outside the United States; gas and oil plants kept open by the same kind of order, except where an order names both; new gas, nuclear and renewable plants built to replace coal; coal used in industry outside power plants

## The niche's parts

Every part has at least one company where one exists. Each role cell carries `"part"`: the part's name as written here.

- **Utility and cooperative coal plant owners**: Regulated utilities, public power agencies and generation cooperatives that own coal units and recover their cost from customers
- **Independent coal plant owners**: Power producers and private investment owners that sell a coal plant's output and capacity in the wholesale markets
- **Coal supply to power plants**: Mining companies that sell thermal coal to power plants, and the railroads and barge lines that carry it
- **Plant equipment, upkeep and emission controls**: Boiler and turbine makers, contract operators, inspection and robotics firms, and suppliers of emission controls and carbon capture for coal units
- **Coal ash and plant site reuse**: Companies that clean up or sell coal ash, and developers that buy coal plant sites to convert or rebuild them

## What a principal expects

Companies: Consumers Energy (CMS Energy); NIPSCO (NiSource); CenterPoint Energy; Tri-State Generation and Transmission; TransAlta; Tennessee Valley Authority; Southern Company; Duke Energy; American Electric Power; PacifiCorp (Berkshire Hathaway Energy); Vistra; Talen Energy; NRG Energy; Hallador Energy; Lightstone Generation; Longview Power; Peabody Energy; Core Natural Resources; Alliance Resource Partners; Navajo Transitional Energy Company; Babcock & Wilcox; NAES; Gecko Robotics (private, venture-backed); ION Clean Energy (private, venture-backed); Eco Material Technologies; Charah Solutions

Events: Each Department of Energy 202(c) order, or renewal of one, that names a coal unit: Campbell in Michigan, Centralia in Washington, Schahfer and Culley in Indiana, Craig in Colorado, and any named since; Court rulings and pending cases on those orders; FERC decisions on who pays the cost of a plant kept open by an order, and the cost its owner reports; Owners' announcements that a coal unit's retirement is delayed or cancelled, with the new date; Coal units that did retire in the last twelve months; EPA's final actions on power plant carbon, mercury and air toxics, wastewater, coal ash and regional haze rules; Presidential exemptions from air toxics limits for coal plants; Department of Energy funding awards and loans for coal plant upgrades or restarts; Sales of coal plants or of the companies that own them; Outages or breakdowns at a unit under an order; Funding rounds of private companies that serve coal plants or reuse their sites

Where to look: Department of Energy: its page of Federal Power Act section 202(c) orders, and its newsroom; Federal Energy Regulatory Commission: news releases and orders; Environmental Protection Agency: newsroom and rule pages for power plants; Federal Register; US Courts of Appeals: opinions on the 202(c) orders; Energy Information Administration: Today in Energy, and the monthly generator inventory; MISO, PJM and SPP newsrooms; State utility commissions of Michigan, Indiana, Colorado and Washington; SEC filings of the owners: quarterly and annual reports; Newsrooms of the plant owners and of the private companies named

These are leads from memory, not facts: a company or an event no primary page shows is left out. At least 10 companies and 8 events of the last twelve months, every plant a figure of yours counts with its owner, and the private companies that raised equity.

## What the lists still lack

The first fill's right cells are kept. Write only these, each company or event whole (a company you mend is written again under its own name with the cells it lacks). A company that does not belong goes in "drop", a list of {"name", "why"}. A series whose title or words were wrong, or a better one of the list in frame/02_frame-the-niche.md, goes in "series", each whole: {"id", "title", "measure", "what"}:

- NorthWestern Energy: no status that a second reader found right
- NorthWestern Energy: no owner that a second reader found right
- NorthWestern Energy: no round that a second reader found right
- Omnis Pleasants (Pleasants Power Station): no status that a second reader found right
- Omnis Pleasants (Pleasants Power Station): no owner that a second reader found right
- Omnis Pleasants (Pleasants Power Station): no round that a second reader found right
- Gecko Robotics: no round that a second reader found right
- Charah Solutions: no role that a second reader found right
- PHNX Materials: no owner that a second reader found right
- PHNX Materials: no round that a second reader found right
- 1 private companies with a latest round stand; at least 2 are wanted, when the niche has them
- event 2026-10-01 'Navajo Transitional Energy Company said that Arizona Public Service ha': no present state that a second reader found right
- event 2026-07-26 'Omnis Pleasants, owner of the 1,278 MW Pleasants coal plant in West Vi': no present state that a second reader found right
- event 2026-06-04 'The Department of Energy set aside up to USD 425 million of Defense Pr': no present state that a second reader found right
- event 2026-02 'The Tennessee Valley Authority board authorized the Kingston and Cumbe': no present state that a second reader found right
- event 2026-01-20 'Craig Unit 1 in Colorado was ready to run again after a valve failed o': no present state that a second reader found right
- event 2025-12-31 'EPA put off by five years, to no later than 31 December 2034, the date': no present state that a second reader found right
- event 2025-12-23 'The Department of Energy ordered two Indiana coal plants, Schahfer and': no present state that a second reader found right
- series erw:state_generation_mix_monthly|eia:US|net_generation_coal_mwh ('US electricity generated from coal in the month (EIA)'): The series is what its title says, but the megawatt-hours made from coal are neither the capacity in operation nor how hard it is run, so it bears on the niche's question only indirectly.

## What time may have overtaken

These cells are right for their day. Look once for a later page; write the cell again only when one tells more:

- event 2026-09-14 'EPA repealed most of the 2024 carbon limits on power plants, which it projects will save U': left open on 2026-10-02, 81 days ago; look for news of US Environmental Protection Agency since that day
- event 2026-09-30 'Consumers Energy put the net cost of keeping Campbell open under the federal orders at USD': left open on 2026-10-27, 56 days ago; look for news of Consumers Energy since that day
- event 2026-07 'A unit of American Electric Power agreed to buy the 710 MW Longview coal plant in West Vir': left open on 2026-10-28, 55 days ago; look for news of American Electric Power, Longview Power since that day
- event 2026-08 'The Federal Energy Regulatory Commission approved an extension through 31 May 2031 of the ': left open on 2026-11-03, 49 days ago; look for news of Talen Energy, PJM since that day
- event 2026-10-01 'The Federal Energy Regulatory Commission rejected the request of TransAlta to recover its ': left open on 2026-11-03, 49 days ago; look for news of TransAlta since that day
- event 2026-02-19 'EPA repealed the 2024 tightening of the mercury and air toxics limits for coal and oil pla': left open on 2026-11-09, 43 days ago; look for news of US Environmental Protection Agency since that day
- event 2026-09 'Vistra retired its Coleto Creek plant in Texas as a coal plant and began to turn it into a': left open on 2026-11-09, 43 days ago; look for news of Vistra since that day
- event 2026-11-13 'The Department of Energy ordered the 1,420 MW Campbell plant in Michigan to stay available': left open on 2026-11-13, 39 days ago; look for news of Consumers Energy, MISO since that day
- ION Clean Energy: its latest round is of 2024-10-16, 26 months ago; look for a later one on the company's own news page, and the news page of each investor it names (Chevron New Energies, Carbon Direct Capital)
- Gecko Robotics: no round is held; look on the company's own news page, and the news page of each investor it names (Cox Enterprises, USIT, XN, Founders Fund, YCombinator)
- PHNX Materials: no round is held; look on the company's own news page
