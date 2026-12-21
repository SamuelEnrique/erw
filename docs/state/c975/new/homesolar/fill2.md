# Fill 2: Home solar after the federal tax credit (United States)

Write `docs/state/c975/new/homesolar\fill2.json`. Follow `docs/state/c975/fill_instructions.md` and the form at the top of `warehouse/thesis/fill.py`. Its head: key `homesolar`, niche `Home solar after the federal tax credit`, geography `United States`.

**The question:** How many US homes add solar in a year, in the country and in its largest states, up to the last year of the homeowner's own credit?

**The niche:** Solar panels on US homes, sold for cash or a loan, or owned by a third party under a lease or power purchase agreement, after the homeowner's own credit (Section 25D) ended for spending after 31 December 2025.

**Left out:** utility-scale solar farms; commercial, industrial and community solar; home batteries sold on their own and grid-scale batteries; solar cell and polysilicon trade beyond the panels sold to homes; solar outside the United States

## The niche's parts

Every part has at least one company where one exists. Each role cell carries `"part"`: the part's name as written here.

- **Installers**: companies that sell and install systems on homes, national, regional and franchised
- **Lessors and loan funders**: companies that own systems under leases and power purchase agreements, and lenders that fund homeowners' solar loans
- **Panels and inverters**: makers of the panels, inverters, microinverters and roof equipment sold to homes
- **Software and marketplaces**: design, sales, permitting and marketplace software that installers and homeowners use

## What a principal expects

Companies: Sunrun; SunPower (formerly Complete Solaria); Freedom Forever; Tesla; Palmetto; GoodLeap; Sunnova; Mosaic; Posigen; Enphase; SolarEdge; Qcells; REC; Maxeon; Aurora Solar; OpenSolar; EnergySage; Solar Insure; Trinity Solar; Momentum Solar; Sunlight Financial; LightReach; Dividend Finance; Lumio; Zeo Energy; Solar Landscape; Haven Energy; Lunar Energy; Span

Events: the end of the 25D credit and the IRS guidance on it; foreign entity rules for leased systems under Section 48E; the end of 48E for leased solar water heating and small wind, and the start and placed-in-service dates of Section 48E solar; tariffs and trade cases on imported panels and cells; California's net billing rulings and the state supreme court case; state rules and credits that answer the end of 25D; bankruptcies of installers, lenders and lessors; mergers and purchases; financings of leased systems; attorney general actions on solar sales

Where to look: irs.gov; treasury.gov; federalregister.gov; cpuc.ca.gov; courts.ca.gov; usitc.gov; sec.gov filings; the claims agents of the bankruptcy cases (Kroll, Epiq, Stretto, Verita); company newsrooms and the wires that carry their releases; state attorneys general

These are leads from memory, not facts: a company or an event no primary page shows is left out. At least 10 companies and 8 events of the last twelve months, every plant a figure of yours counts with its owner, and the private companies that raised equity.

## What the lists still lack

The first fill's right cells are kept. Write only these, each company or event whole (a company you mend is written again under its own name with the cells it lacks). A company that does not belong goes in "drop", a list of {"name", "why"}. A series whose title or words were wrong, or a better one of the list in frame/02_frame-the-niche.md, goes in "series", each whole: {"id", "title", "measure", "what"}:

- Palmetto (LightReach): no owner that a second reader found right
- Palmetto (LightReach): no round that a second reader found right
- GoodLeap: no status that a second reader found right
- GoodLeap: no owner that a second reader found right
- GoodLeap: no round that a second reader found right
- SunStrong Management: no status that a second reader found right
- SunStrong Management: no owner that a second reader found right
- SunStrong Management: no round that a second reader found right
- Silfab Solar: no round that a second reader found right
- Aurora Solar: no round that a second reader found right
- event 2026-09-11 'The Commerce Department found that solar cells and panels from India, ': no present state that a second reader found right
- event 2026-08-06 'The President set minimum import prices on solar materials, USD 0.38 p': no present state that a second reader found right
- series erw:home_solar_net_metering_annual|home_solar:US|systems_added ('Homes that added solar in the year, net, United States (EIA, net metering)'): no second reader has read it
- series erw:home_solar_net_metering_annual|home_solar:US-CA|systems_added ('Homes that added solar in the year, net, California (EIA, net metering)'): no second reader has read it
- series erw:home_solar_net_metering_annual|home_solar:US-FL|systems_added ('Homes that added solar in the year, net, Florida (EIA, net metering)'): no second reader has read it
- series erw:home_solar_net_metering_annual|home_solar:US|systems ('Homes with solar at the end of the year, United States (EIA, net metering)'): no second reader has read it
