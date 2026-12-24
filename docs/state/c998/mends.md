# Round 2: what the second readers found missing or changed (24 December 2026)

The cells marked wrong are in `docs/state/c998/marks/PART_marks.json` with the reason. Below is what the store lacks. Each is a LEAD, not a fact: open the page, by the rules of
`docs/state/c998/filler.md`, and write only what a readable primary page says. A lead with no readable primary page stays out, and is listed as such in the reply.

**A (gas, listed and young).** Boom's Crusoe order for 29 turbines, ended by Boom's chief executive in late September 2026 (press only so far: look for a page of Boom or Crusoe; if none,
the event stays as announced, with `state` "final" on the order as announced and a `note` that its later state is on no readable primary page). Boom's core first fired 21 November 2026. ERock's
12 November release: building of the El Paso plant has begun. Arbor: GridMarket's order for up to 5 GW, the USD 55 million round of October 2025. Crusoe: 29 GE Vernova turbines (near 1 GW), Bergen engines (438 MW).
Mainspring: a round after April 2025. VoltaGrid: whether the mid-2026 deals closed. SoftBank's writedown on cancelled power equipment orders (November 2026: its own results page). Prices that did
not say what they buy (`gas_listed` e4, e10, e14, e16, e24.state, e25, e41): write each again so that the "what" says it (equipment only; the whole plant; with pipelines; with batteries; whose share).

**B (site finders, batteries, buyers and rules).** Fermi's notes: USD 431.25 million with the option taken. Giga: running against being built. ThinkLabs' Series A of USD 28 million (the law firm's or the investor's page).
Splight and GridCARE: rounds. The AI Energy Management Alliance (16 September). QTS and Lancium with the City of Turkey (9 October). Texas: the agency resumed its permit review in November (the agency's
own page, or a law firm's quotation of it). ERCOT's restart of approvals: what it covers and what it does not. Project Jupiter's air permit: the order of 5 August withdrawn on 10 August; the December hearing.
Socrates South runs; who owns it now. Liberty and the AI lab: 1.2 GW. Fluence's fourth-quarter orders. ZincFive: the share's delisting on 21 December. Form Energy's August round. Redwood and Crusoe, 23 October.

**C (fuel cells, reactors).** Cheyenne: who owns it, who buys its power, on what conditions, and the date. Nebius and Bloom: what runs. PowerCell's order of 20 November. Aalo's later round; Radiant's second close (17 February);
TerraPower's investors as its page tells them; X-energy and AEP (agreed in August, announced 19 October); Amazon's options on X-energy; Deep Fission's sale of 16 October and the share sale of 18 December;
Aalo-X against Aalo's zero-power unit; Oklo's Groves-1 cleared on 11 November; Oklo and Centrus (12 November); the Navy's choice of Radiant (20 October); NuScale's statement on Romania (10 December).

## How a mend is written

You write `docs/state/c998/fills/mend_X.json` and `mend_X_cards.json` (X is your letter), the same forms as `docs/state/c998/filler.md`, holding ONLY what is mended or new; never touch
another file of `fills/`. Read the part's `fills/PART.json`, `fills/PART_cards.json` and the wrong marks with their reasons first.

- **A wrong company cell**: the company again under its exact name, with only the cells you write anew. **A wrong card field**: the card again by name, with only those fields.
- **An event that is wrong, or whose state is wrong or out of date**: the whole event again (words, page, passage, and its `state` as of the latest page you can read), with one more key,
  `"replaces"`: the old event's `what`, copied exactly from the fill (a script checks that it finds one). **A new event** has no such key. A new event must not tell what another already tells.
- A cell that cannot be put right from a readable primary page: leave it out and say so in the reply (the wrong one does not enter the store).
- `fill.py check` does not know the key `replaces`: check a copy without it (write the copy to `runs/c998/mend_X/`), and `cards.py check` your cards file.

About 20 web searches and 35 minutes. Reply in at most 12 lines: how many mended, how many new, what could not be mended and why.
