# The Texas turbine list, counted again (second reader, aipower p2_permits, 24 December 2026)

Own code: `runs/c998/p2_permits_reader/count.py`, on the file fetched today (sha256 537a3eeb...). The 51 issued rows of the data file match mine, day for day.

1. **Standard permits: right.** 32, median 19.5 days (2 to 44). One more is left out for its two dates, Abilene DC 1 (177263, a datacenter's): 6 days in August 2024, its amendment 11 days in January 2025.
2. **Major source review, 14, median 342 (212 to 883): wrong by one row.** Permit 177473 (Entergy Texas, Liberty, 189 days) is coded N316; the list's key says N# is a nonattainment permit, which the agency's fact sheet counts as federal review with PSD. Right: **15, median 328 (189 to 883)**.
3. **Case by case, 5, median 162: wrong for the same row.** Right: **4, median 159 (18 to 293)**. Mend `route` of 177473 in the data file, and the script, which reads only the PSD column.
4. **One developer: right.** Fort Worth Power Core (spelled two ways) 14 of 32; the other 18 have a median of 16 days (2 to 37).
5. **Pending on 7 October 2026: right.** 11 standard, median 37 days (14 to 103); also 7 PSD and 1 case by case. Two more rows on the pending sheet (182248, 181059) are issued on the other sheet, in August: the sheet is not kept clean, and the data file rightly drops them.
6. **No standard permit after 29 July 2026, none issued of those received after 10 July: right**, amendments and renewals included.

Do the words claim more than the list?
- **"Of the turbine permits issued in Texas": yes, too much.** Say "on the agency's list". Fermi's Project Matador (181009, PSDTX1670) is not on it, though issued 25 February 2026, 208 days after receipt, which is under the range's low end; nor is Pacifico's 7,650 MW GW Ranch. With Matador, major review is 16, median 317.5 (189 to 883).
- **What it covers: said well** (turbines only, any use, a permit is not a plant). Add that 20 MW is the project's output: some machines are of 4 MW.
- **"Took" is not the whole wait.** It is received to issued: no preparation, no withdrawn or voided cases, no still-pending ones. Received dates can be reset: 178642 (2 days, the low end) and 178571 carry numbers of December 2024 but received dates of September and October 2025, so an earlier filing is likely; the list does not say.
- **The pause is only consistent with the pending ones; it does not explain them.** The governor's letter is of 21 September 2026, 54 days after the last standard permit, and covers datacenter work only; the list gives no use. On 21 September only one of the eleven had waited longer than the longest standard permit took (44 days); on 7 October, four had. The other seven are within the usual range.
- **Stale:** the list is eleven weeks old. The agency resumed its review on 13 to 16 November, and Kilby (181895, "Pending") was approved on 16 December by press account. Keep "on 7 October 2026" in every sentence.
