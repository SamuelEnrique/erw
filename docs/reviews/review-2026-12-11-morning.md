# For Samuel, 11 December 2026 (chain 860, desktop window 1): what changed on Friday's path

**Friday's path: no figure changed.** One sentence changed: the hover "CO2 method" on tab 1 no longer says the warehouse holds no marginal rates (row BW24), so it can be opened now. Three landings today (11:17 UTC `05bc47885`, 12:42 `e97c7b879`, 16:45 `f07ad185d`); after each, all 50 of the path's figures read the same on production, and the 29 live pages showed 0 differences.

## A. Friday's rows (BW24, BW66 to BW73)

- **BW24 mended and landed** (11:17 UTC): the hover under the battery tab's table now ends "This is the average rate of the grid in each hour, not a marginal rate; the row under it gives the marginal rate (its method is beside this one)." The generator tab's hover the same way; the Decisions method note too. Neither file is frozen.
- **BW66 to BW73** (Research's written answers: a first year, ties in a rank, a month or day named, a date written the US way, a state written "TX"): mended by chain 840 at 05:57 UTC and not landed when its window closed; landed with BW24.
- Every other row marked "before Friday" was already landed (BW1, BW20, BW25, BW30, BW31, BW37, BW43, BW59, BW60).

## B. Record 4's turbine: 500 kg CO2 per MWh

- **Right for what the record says it is.** EIA, *Assumptions to the Annual Energy Outlook 2026, Electricity Market Module*, Table 3, the aeroderivative combustion turbine: 9,447 Btu per kWh (https://www.eia.gov/outlooks/aeo/assumptions/pdf/EMM_Assumptions.pdf). Times EIA's 52.91 kg CO2 per MMBtu of gas: 499.8 kg per MWh. Not mended.
- **But it is a new unit at full load.** EIA's *Electric Power Annual*, Table 8.2 (https://www.eia.gov/electricity/annual/xls/epa_08_02.xlsx): the US gas-turbine fleet's tested heat rate, 2025, is **10,975 Btu per kWh, 580.7 kg per MWh**.
- **This touches step 4.** At the marginal rate the record says the turbine beats the grid (557 kg per MWh in Texas against 500). The turn holds only for a turbine better than about 10,530 Btu per kWh. At the fleet's tested rate it would not turn. Say "a new aeroderivative turbine at full load" if record 4 comes up.

## C. The planner's tables and its cost

- **The seven tables are in the live set** (landed 12:42 UTC as `e97c7b879`, loaded 12:47 to 12:50): EIA crude imports by country, LNG exports, retail gasoline and diesel prices, weekly petroleum stocks, retail electricity prices, EIA-860M's operating generators, and the hub price history for CAISO and SPP only. 328,658 rows; each table's live count equals its file's.
- **Licenses:** EIA is public domain. Of the hub price history, ISO-NE, MISO and NYISO stay out (their terms are not cleared); CAISO and SPP are public.
- **EIA-860M's generators:** session 19 held this table out of the live set. Your instruction of 11 December overrides that; the change is in `live_set.yaml`, with a note.
- **Nothing a visitor sees moved:** 0 differences on the 29 live pages after the landing and after the load. Friday's path walked on production after both: every figure the same.
- **Ask's first example** after the load: 8,927 MW, 9 seconds, USD 0.17.
- **The planner reads them:** the seven tables' questions put to the planner directly (past the written answers): five answered, as the written answers do (US crude imports from Canada 3,910 thousand barrels a day in 2025; LNG exports 532.4 billion cubic feet in September 2026; gasoline USD 3.82 in November 2026; crude stocks 424.6 million barrels), except that the Texas residential price is the simple mean of the months, USD 154.13 per MWh, where the written answer weights by sales (15.40 cents per kWh). Two refused because the warehouse could not reproduce the planner's numbers: the check working.
- **The sixty again** (12:52 UTC, on the live set): 43 answered by written answers, 9 refused without a model call, 7 reached the planner. USD 0.70 for all sixty (10 December: USD 4.57).
- **One question under USD 0.05, three ways:** the planner's own answers to i07, c01 and c12 cost USD 0.032 to 0.038 (cache warm from the question before). Ask's first example scoped to ERCOT (the /ask?grid= path) cost USD 0.091 cold and USD 0.046 warm, the same 8,927 MW.
- **Two faults found and mended** (typed questions answered by the planner only; not Friday's path; landed 16:45 UTC, `f07ad185d`):
  - The Texas price card showed **12** (the months it averaged), not 154.13: the card took the first number of the sentence that the files reproduce, and a count of rows is one. On 10 December the same rule showed 31 (days) for the North hub gap. Of 31 planner cards held, the mend changes those two only.
  - The nuclear capacity question (d08) was refused with every figure matched: a date was compared as text ("2024-04-01" against "2024-04-01T00:00:00Z"). Now answered: 103,698.4 MW. The only refusal held that it turns.
- **Left as it is:** the SP15 question (d11) is refused because "31 December" and "21 August" (days without a year) are not found again by Ask's own number check. Safe, and the check is Ask's.
- **Not under USD 0.05 for a new, cold question:** Most of a question's cost is fixed before the planner reads anything: the planner's first call lists every public table (about 22,000 tokens), and its prompt is cached for 5 minutes only. Both sit in files frozen for the SCV review. Two changes after the freeze would cut it: a list of the live tables only, and a one-hour cache (`docs/state/after_freeze.md`, AF8). A lower-effort trial cost more, not less (USD 0.85 for three questions).

## For your ruling

- **Scoping a typed question to the one grid it names: tried, not recommended.** Ask's first example cost USD 0.170 unscoped and 0.091 scoped. But on ten questions naming one grid the answers were the same and the scoped cost higher, USD 1.26 against 0.91: some grid tables (ERCOT's demand history) are outside the grid's scope, so those questions are asked twice. The prototype is kept on `wip/c860-F`, not landed.
- **After the SCV freeze:** the planner's table list cut to the live tables, and a one-hour prompt cache (`docs/state/after_freeze.md`, AF8).

## Spend

- USD 3.63 of USD 8 (`docs/state/spend_c860.csv`): the effort trial 0.85, Ask's first example 0.17, the ERCOT scope trials 0.14, the sixty 0.70, the seven 0.51, the grid scope trial on ten questions 1.26.
