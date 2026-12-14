# Public EV fast charging in the US

Its own question: How many public fast-charging ports does the US have each year, and how many electric vehicles do they serve?

Fit check of 2026-12-14 (run's catalog, held grids and battery or storage series not offered): fits, 3 series a run can draw of 3 that fit. Geography for a run: United States.

## The series a run offers its writer

- 81 series, 3 of them the niche's own (marked with their measure): `series_offered.csv`; the writer's text word for word: `series_offered.txt`.
- The writer is told: trend 1 on [W1] (`erw:afdc_station_counts_annual|afdc_st:US|ev_ports_dc_fast`), trend 2 on [W2] (`erw:afdc_station_counts_annual|afdc_st:US|ev_locations`), trend 3 on [W3] (`erw:afdc_vehicle_registrations_annual|afdc_reg:US|registrations_ev`).
- Built without the small call for the series' words: a paid run makes it (about one cent) and may offer more series after the niche's own; the niche's own series and the trends above do not depend on it.

## The charts a run can draw

- Chart 1: public DC fast charging ports in the United States near the end of December. `erw:afdc_station_counts_annual|afdc_st:US|ev_ports_dc_fast`, 12 values, 2014-01-01 to 2025-01-01; `chart_1.py` and `chart_1.do` read the table `afdc_station_counts_annual`; the Python file was run on 2026-12-14 and gives these values; the same values as chain 905's build
- Chart 2: public electric vehicle charging locations in the United States near the end of December. `erw:afdc_station_counts_annual|afdc_st:US|ev_locations`, 16 values, 2007-01-01 to 2025-01-01; `chart_2.py` and `chart_2.do` read the table `afdc_station_counts_annual`; the Python file was run on 2026-12-14 and gives these values; the same values as chain 905's build
- Chart 3: light-duty electric vehicles (EV, not plug-in hybrids) registered in the United States (DOE AFDC). `erw:afdc_vehicle_registrations_annual|afdc_reg:US|registrations_ev`, 10 values, 2016-01-01 to 2025-01-01; `chart_3.py` and `chart_3.do` read the table `afdc_vehicle_registrations_annual`; the Python file was run on 2026-12-14 and gives these values; the same values as chain 905's build

## What a run still needs

- The writer: the two structure calls, then the checks that call the model. None can be made until the key returns (1 January 2027).
- The research: the run's searches for the market, its companies and the last twelve months are paid calls. No events store has been built for this niche: the stage before the writer needs the key too.

