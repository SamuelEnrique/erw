# Progress of chain 896 (portable laptop, window 3, sessions 18000 to 18099: the battery tab's CO2 figures audited)

Samuel's start line (11 December 2026): unattended for 90 minutes, then stop; rules of chain 830 hold; model spend USD 0 (no model API is called); work only in `erw-l3`; lands nothing; documents to main, code on `wip/c896-carbon`. Audit the battery tab's two CO2 figures for the default case (ERCOT, 100 MW, 4 hours): +4,721 t a year at the grid's average hourly rate and -9,942 t at EPA AVERT's marginal rate. Page: `docs/reviews/carbon-audit-2026-12-11.md`, the verdict in its first line.

Started 21:20 UTC; stops by 22:50 UTC. Session numbers 18000 to 18099 found free in every branch's commit messages on origin. No resume file: the chain is 90 minutes and leaves its page and this note.

## Steps

- 21:24 (18000): EPA's 2023 AVERT regional data file for Texas fetched once from EPA's public address (`runs/c896/dl_rdf/`, not in git). The AVERT tables are not in the live set or the Redivis draft, so the rate is computed from EPA's own file by this chain's own parser.
- 21:30 (18001): `runs/c896/audit.py`: both figures recomputed without the site's code: +4,720.6 t and -9,942.4 t for 100 MW (47.2056 and -99.4235 t per MW, 359 of 364 days), the page's to the ton. The hourly AVERT rate matches the page's file to 0.0001 kg/MWh; EIA's intensity from the live set to 0.0005.
- 21:36 (18002): `runs/c896/audit2.py`: the RDF's hours are UTC-6 (correlation with EIA-930's Texas coal and gas 0.9988, against 0.98 an hour either way); AVERT's own curve at the page's year's hourly fossil load gives -85.3 t per MW (-8,530 t) over 351 days; the same year (November and December 2023) shows the month-hour means overstate the addition by about a quarter.
- 21:42 (18003): two reading agents sent for the published ERCOT marginal estimates (papers; eGRID, Cambium, WattTime and recent reports). Waiting.
