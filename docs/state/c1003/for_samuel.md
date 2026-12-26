## For Samuel to rule

**Before anything opens: 11, 13, 15 and 16.** The rest can wait; each has a safe state now.

1. **ERCOT's report paths.** Your ruling 2 of 6 November says no new request goes to `/misapp` and `/misdownload`, but for the daily price pull. The daily run still asks them each day for battery offers
   (`run_daily.sh:462`, `ercot_dam_esr.py --daily`) and a weekly job does too (`dm_ercot_sced_pull`), while three method notes say that nothing does. The daily one was approved in the prompt of session 116, before the ruling, and the ruling does not name it. Its runs since 22 November timed out. Stop both, or allow them? This chain stopped nothing.
2. **SPP's wind and solar shares** (C1003-66): SPP's own file, or months left blank where EIA repeats hours? SPP's file is the better record.
3. **ERCOT's day-ahead prices of 7 and 8 November** (C1003-80): fill them from the yearly workbook already on the machine? Your default of 17 November was not to.
4. **ComEd's signed load** (C1003-46): about 45 percent of 9 GW from its deck, or the 6,500 MW under agreement in the ERW's table?
5. **The board's off-peak change across a holiday** (C1003-14): leave it blank when one of the two days is a holiday and the other is not?
6. **EIA's archive of state sales.** EIA's robots file now refuses `/electricity/data/eia861m/archive/`, which `eia861m_sales.py` reads. The copy held stays good; the connector should not ask again without your word.
7. **The customer's battery under four hours** (C1003-121): your decision of 29 November makes 399 kWh save more than 400. Put 85 percent at every length, or keep it with a warning?
8. **The price explorer's first sentence** (C1003-135): it says evening prices run "wider" than midday's, and midday's were the wider in 7 of 12 years. The new words are in the row.
9. **A publisher's own error** (C1003-147): EIA gives four Texas and Arizona batteries the code of a Washington utility. Correct it in the ERW, or print a note beside it?
10. **Counts of held rows** (C1003-150): `/data` and `/deals` tell a visitor how many rows a held table has. Is that meant?
11. **Held figures in words** (C1003-65 and 181): the places are in `runs/c1003/held_page_files.md` on lab-desktop. Taking them out of the files does not take them out of git's history. Is that enough?
12. **Hours that EIA filled later.** Its six-month files now hold four hours that the events leave blank. With them California's effect of 2020 goes from 11.47 to 9.92 percent and New England's of 2025 from 6.75 to 9.69. The pages say that nothing is filled: keep that, or take them?
13. **Rates of utilities whose terms are strict** (`/learn/bill`). As written: PG&E bars programs that copy for use on a website; Edison's host refuses all robots; San Diego allows personal use and no republication without leave; Oncor and CenterPoint are in the license record as "needs written permission". Your ruling of session 140 calls tariff lines public filings and is on CenterPoint's record only. Does it cover all five? Without a yes, the page should wait.
14. **San Diego's season** (C1003-189): by the letter of your ruling of 14 October the page would open on summer.
15. **Battery cards at launch** (C1003-237): `/research` hides them by your ruling of 4 December, and their addresses would open with it on 4 January. By the code, the daily chart pictures answer at their addresses already, those on batteries too (C1003-257). Shut for the public too?
16. **The rig count** (C1003-244): the count is Baker Hughes's, which EIA prints "with permission". Our record calls the table public, and it is in the live set, the Redivis lists and the package. Hold it as ICE's prices are held until its terms are read, or let it stand?
