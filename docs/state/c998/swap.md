# The swap: facts that stood on hosts closed by their terms (chain 998, session 42054)

The task bars any source whose terms of use bar automated readers. The page reader does not read terms, and we found on 24 December that 31 hosts of ours are closed that way: `docs/state/c998/hosts_closed.md` (the words) and `closed_hosts.txt` (the list). **Nothing on them may be opened or cited again, not even from the kept copy, and what a cell took from them may not be used as a lead's figure.** Everything that stood only there leaves the store.

Your part: find the same facts, or as much of them as is told, on pages that may be read. In this order: a filing (Form D, 10-Q, 8-K, S-1 of the firm, its customer or its investor on sec.gov/Archives), a state's or a city's record, a customer's own page, an investor's own page, the firm's release in a partner's newsroom.

- **Before the first page of any host new to this chain** run `python docs/state/c998/closed.py host HOST` (from the worktree, with the venv's python). A host whose terms bar automated readers is closed: add it to your reply, not to the list. "No terms page found" may be read; say so in your reply.
- `docs/state/c998/filler.md` holds for the rest: the page's own words, no wire, no database, no refusal gone round, own scratch in `runs/c998/PART/`.
- Write `docs/state/c998/fills/PART.json` and `PART_cards.json` (`by` "filler, aipower PART"). An event that replaces one of the store: write it whole, `gap` set to the old one's first eight to twelve words. A card is written whole for what the open pages bear, `not_found` for the rest.
- A fact that only the press tells: `PART_press.md`, one plain sentence, paper and month, no figure.
- What is not found is not found: say so. A shorter true report is wanted, not a full one.
- At most 20 web searches each. Checks clean (`fill.py check`, `cards.py check`, `fix_fields.py`), and `closed.py scan` over your files. No em dash, no figure of PJM, MISO, NYISO, ISO-NE or SPP, no commit.

## s_startups

The cards of Mainspring Energy, Emerald AI, Torus, Antora Energy, Heron Power, ThinkLabs AI, Aston Power and Parallax, whole, and the stage of Verse. For each also the ladder's row (rung, customer, why, url, said, as_of) in `docs/state/c998/fills/s_ladder.json`, in the form of `p4_ladder.json`, by open pages only. Likely places: Form D; AEP's and EdgeConneX's pages for Mainspring; investors' pages for all; POET and South Dakota's records for Antora; Vantage's and Intersect's pages for Heron; Southern California Edison, Duquesne Light, the national laboratories for ThinkLabs; Hydra Host for Torus; the utilities and Oracle's partners for Emerald AI (not nvidia.com, not oracle.com).
A firm with fewer than four of the seven facts on open pages leaves the table: say which.

## s_events

By their numbers in `agent/aipower/aipower_v4.md`: INNIO's orders and slots (S83, S118, S559; a filing of INNIO's own would do), Jupiter's fuel cells and who bears their cost (S212; the state's records, Bloom's, BorderPlex's pages), the Abilene plant (S414; Texas' air permit, Crusoe's page), VoltaGrid's debt (S573; its own page of November 2025, a filing), NVIDIA's guarantee (S133; SB Energy's prospectus S134 holds most), AEP and Mainspring's 1.6 GW (S101; AEP's filing or page), the EdgeConneX datacenter that Mainspring's generators serve (S566; EdgeConneX's page), Foresight's survey and what a late landlord owes (S472; the study itself, or the leases in the store), Foresight's round (S503), the proving of plants of several makers (S498; another seller or buyer who names the need), air permit software (S484), and Form Energy's Series F (S314).

## s_reactors

The cards of Radiant, Aalo Atomics, Last Energy, Blue Energy, as annex C and section 10 use them; X-energy, Oklo and Deep Fission where the store has them (all three file with the SEC or were listed). Blue Energy for Crusoe in Texas: the first date, the later one, the date told now (S135, S136, S275), by the Nuclear Regulatory Commission, Crusoe or a filing. The rounds of the year among these (Blue Energy's 380, Aalo's, Radiant's) from an investor's page or Form D. The investor pairs of `funders4.md` whose page is on a closed host: find another page for the pair or list it as lost, in `docs/state/c998/fills/s_pairs.json` (form of `p3_annexb_lead.json`).
