# Round 2 of the store (chain 998, 24 December 2026): what to add to the course's task `lists/fill2.md`

Read `docs/state/c998/filler.md` first (its rules hold), then the task. You write `docs/state/c998/agent/aipower/lists/fill2.json` and `docs/state/c998/fills/round2_cards.json`. To rewrite an event the
store has, set `gap` to its first eight to twelve words, copied from the store's list (`warehouse/thesis/lists/store/` is not made yet: the events stand in `lists/fill1.json`).

**First, the wrong cells, from the readers' reasons:**
- X-energy, role: it "designs" or "develops" the Xe-100 (its 10-Q: no reactor delivered, no final investment decision). Deep Fission, role: the park is of the Great Plains Development Authority, as the 10-Q words it (never "owner").
- Meta, role: one plant named by Will-Power OH, LLC (a Williams company by the siting board's bulletin https://content.govdelivery.com/accounts/OHPUC/bulletins/3e43bed): write only what the pages bear.
- Boom's order from Crusoe, state: no page of either says it ended; `state` "not known" words are enough, and the note says what the press reports. NVIDIA and SB Energy, state: open on 24 December 2026: the first
  USD 1.5 billion is prepaid, the shares and the second sum wait on the public offering (the S-1). National Grid and Joulent, state: contributions USD 355 million, the stake carried at USD 1,263 million, up to USD 486 million
  still committed (note 9). AEP's fuel cells (January 2026), state: from AEP's third quarter 10-Q, which no longer mentions conditions. NuScale and Nuclearelectrica: the owner said it ended the partnership (World Nuclear News, 9 December 2026,
  if its page may be read; else the state is Nuclearelectrica's own page).
- NuScale and ENTRA1's cost of USD 507.4 million: incurred in 2025, the last of it settled by 30 June 2026 (the event is dated wrongly).

**Then, the leads no list holds (each needs its own primary page; a lead with none stays out):**
1. NTT DATA and Bloom, 900 MW, 5 November 2026. 2. Reverion's Series B, completed 17 December 2026 (Aviva Investors, RWE Generation, De Hoge Dennen). 3. X-energy, Amazon and Vistra at Beaver Valley, 21 December 2026.
4. An Act signed on 3 December 2026 that tells FERC to set transmission charges for large computing loads: its number, its sections on on-site or co-located power, their dates. 5. FERC's order of 17 December on co-located load.
6. The site of Solaris's Stateline contract, in Memphis or Southaven, and its connection to the grid of the Tennessee Valley Authority, reported 29 November 2026: Solaris's or SpaceX's or the utility's own page, if any.
7. Kilby's (Pecos, Texas) air permits, 16 December 2026: the state agency's page or the developer's. 8. ERCOT's December slides: the projects left out of the audit's three classes, by number and megawatts. 9. Project Jupiter's output cap of 1,600 MW, October 2026.
10. PowerCell and Bosch, definitive agreement, 22 December 2026. 11. Blue Energy's USD 110 million from Texas (9 December) if the store lacks it.

A company with no readable page for its status or owner (Pacifico Energy, Joule Capital Partners, ON.energy's owners, Vantage's, ThinkLabs' round, Splight's round): one look each at a page not yet tried, else a line in
`not_found`. At most 20 web searches, about 40 minutes. `fill.py check` and `cards.py check` say clean. Reply in at most 12 lines.

# For the gatherer (`agent/aipower/gather1.md`): what is done, and the leads left

Done today by five fillers and nine second readers: every event left open was looked at once more (`docs/state/c998/fills/mend_D_looked.md`), the rounds and the investors, the Act of 3 December 2026, ERCOT's December
counts, the Texas permits, New Mexico's permit, Cheyenne. Do not search these again. `docs/state/c998/press_notes.md` has what only the press tells.

Left, in this order:
1. **What one unit earns and costs, beside the grid.** The report has dollars a megawatt; it lacks the price of the power: dollars a megawatt-hour of on-site gas, fuel cells and small reactors where a filing gives the parts
   (a contract's yearly payment and its megawatts; a fuel cost passed through; a heat rate from a maker's product page), and what a datacenter gains from an earlier start (a lease a megawatt a year from a filing: Galaxy, Applied
   Digital, Cipher, TeraWulf, IREN, Core Scientific, CoreWeave). One or two filings of each kind. Texas and California grid prices are in the ERW's tables.
2. **Months from order to power, by technology**, each from a filing or a release that gives both dates of a thing that now runs: xAI's Memphis turbines, Socrates South, Bloom at Oracle, Redwood and Crusoe, ERock, VoltaGrid at San Marcos or Shackelford, Fermi's table.
3. **What happens to the plant when the grid arrives**: contract terms on termination, relocation, backup duty, in the 10-Qs of Solaris, ProPetro, Liberty, ERock, Williams, Bloom.
4. X-energy, Amazon and Vistra at Beaver Valley (x-energy.com, 21 December 2026). ThinkLabs' own page names the lead of its Series A. Joule's role again: Caterpillar's release says "four gigawatts of total energy" and no more than that.
   Kilby's (Pecos, Texas) air permits, granted 16 December 2026 as the press reports: the state agency's own page.
5. Of the pages behind the first-rank events: a term, a price, a buyer or a condition the store's passage leaves out.
Rank is 1, 2 or 3.
