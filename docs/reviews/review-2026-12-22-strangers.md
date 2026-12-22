# The stranger on 4 January: what would embarrass ERW on its first public day

Chain 995, part D, 22 December 2026. For Samuel. One ranked list, the worst first.

**How this was read.** Three strangers (a venture partner, a frontier lab's energy lead, a reporter) each read the
pages that the launch audit (`docs/reviews/launch-audit-2026-12-22.md` on `wip/c990-launch-audit`, first version)
calls "Ready now" or "Ready with mends". The audit's pictures are on the laptop and not in its branch, and this
machine may not build the site, so **nobody here saw a page**. They read the audit, its 72 strangers' reads (which
quote the pages) and the pages' words in the site's source. Where a line below says "checked", I opened the source
file myself. A figure quoted from a read is a model's reading of a picture and should be looked at once on a screen
before anyone acts on it. Their full answers: `docs/state/c995/strangers/`.

**Since checked on the running pages.** The launch audit's third version checked these twenty items with the
site open. Three items below are wrong in part and one is confirmed; see "The audit's check" at the end before
acting on items 1, 11, 15 or 19.

**The audit's second version.** The three read the first version (commit 796bd5766a). While they read, the laptop
pushed a second (1d5db783d7, rows C990-31 to C990-42). I read its new rows against this list at 11:52 UTC. It now has
rows for item 13 (C990-35) and item 8 (C990-38), and for the films' phone width (C990-39). It found by hand that the
event pages' charts draw a table held for a license (C990-33): the same kind of fault as item 1, on pages it already
holds back. Its tool for that looks for the names of four eastern grids and would not see the datacenter table on
the map. Items 1, 2, 3, 4, 7, 10 and 12 have no row in either version.

**In one line.** None of the three found a wrong number they could prove. What they found is a site that says more
than it holds, shows its workshop, and does not say who it is.

| # | What a stranger meets | Where | Who raised it | The audit | Before 4 January |
|---|---|---|---|---|---|
| 1 | **A held table on an open page.** The project map's lede says "the datacenters the ERW holds, on one map" and a read counted 278 of them drawn, while the tracker says "The hold covers every row of the table" and the license record says `datacenter_facilities` has needed a license since 21 October. One page is wrong, and if it is the map the fault is a licence fault in public. (Checked: the lede, the license record. Not checked: what a visitor's screen draws.) | `/map` | Venture | Missed in both versions. The second version found the same kind of fault by hand on the event pages (C990-33) | Blocks opening the map until a person looks |
| 2 | **Who made this, who pays, how to write to them.** About: "built at Stanford's GSE, Doerr, and Engineering schools". Terms: "a Stanford student research project". No funder, no role beside a name, no address to write to anywhere in About, Terms or Privacy (checked). The reporter: "the first thing I would put to the university's press office". | `/about`, `/terms` | Reporter, venture | Missed | Blocks opening About. Needs Samuel's own paragraph |
| 3 | **A ready view shares its address with a held one.** A page's status is read from its path alone, and `/datacenters` opens on the held list unless the address says `view=grids` (checked: `site/lib/release.ts`, `site/app/datacenters/page.tsx` line 40). So opening the ready view opens the menu's "Datacenter tracker" on a refusal. The same for the calculator's "all grids" tab, with 94 "license needed". | `/datacenters`, `/cost-of-power?view=allgrids` | Venture, reporter | Missed | Blocks opening both |
| 4 | **The battery sentence, already public.** "earned USD 80.40 per kW ... covered its debt 2.58 times", stated flat, on the Batteries page, on Home and in the film open today. The same page says the model is 5.71 times what ERCOT awarded and the battery's net present value is USD -58.39 million. The lab's lead: it is "several times what the fleet was paid". The venture partner: "it says bankable where the page's answer is no". | `/cost-of-power/battery`, `/`, `/demos` | Lab, venture, reporter | No row. It noted that the page gives no yes or no | Mend: the words Home already has in a note, "would have earned with perfect foresight", in the sentence |
| 5 | **"The live, citable record of the US energy system", over a page that is neither.** Three of six prices say "license needed", gas and oil are a week older than power, the Digest is paused. And the page that tells a reporter how to cite says to copy a line from a file whose download answers 403, and "until then the dataset is not open". | `/`, `/data` | Reporter, venture | C990-9 and C990-26, in part | Mend the title or the page; rule on downloads |
| 6 | **"License needed", everywhere, with no one place that explains it.** 3 on Home, 18 on Power prices, 48 on the comparison, 45 on large load. A stranger reads it as "they do not have the license". The licenses page adds "None had been sent" and "no lawyer has read it"; the note that MISO's terms forbid automated access sits in machine notes. | Every page | Reporter | Handled page by page, never as one matter | Mend: one short paragraph in Terms, in a person's voice, and fewer cells that say it |
| 7 | **The menu advertises what is shut.** If the audit's verdicts are followed, nine entries are grey and marked "in review": deals, capital flows, equities, the datacenter tracker, contracts, events, grid conditions, the shoulder hours, and Thesis Builder, whose own line ends "Internal". Home's text promises "the deals" and the Thesis Builder. "Shut and advertised is the worst of the three." | The menu, `/` | Venture, reporter | Missed as a whole | Mend: a held page leaves the menu and Home's text on the day |
| 8 | **The workshop in the visitor's footer.** "Decisions on this page (each with the session that made it, and the ruling where one exists)", "(session 67)", "chain 795", "the owner's ruling of 12 October 2026", "No person chooses it", a robots note with "session 5304". The reporter reads it as: agents build this site and it does not say so. | Most tools, `/states` | Reporter, venture | First version: C990-20 for one page. Second version: C990-38, more than 60 pages. Nothing yet on saying how the site is built | Mend: no session, chain or ruling in a visitor's words, and one honest line in About on how the site is built |
| 9 | **Texas three times under one name.** Three heat maps titled "ERCOT HB_HUBAVG" with different numbers and three bars named "ERCOT". "A plain labelling error to anyone who knows a load zone from the hub." | `/cost-of-power?view=grids` | Lab, venture | C990-25 | Blocks opening the view |
| 10 | **Large load claims more than it holds.** First table: "ERCOT, 2 sites, 191.26 MW" (generation asking to connect, not load) above a wall of "license needed". "Where can a gigawatt go?" has five rows and no Entergy. Oncor's 10,000 MW "On now" (all large load, not data centers) sits beside ERCOT's 3,900 MW observed running, not reconciled. | `/datacenters?view=grids` | Lab, venture, reporter | C990-21 only moves the good part up | Mend: drop the first table, retitle, name the gaps |
| 11 | **A page that disagrees with itself.** Generators: headline 58.54 against its own menu's 59.85; net present value -53.41 million against the footnote's -76.66 million (from a read; not checked here). The checker proves each figure matches its table, not that a page agrees with itself. | `/cost-of-power/seller` | Venture | C990-10, C990-2 | Blocks opening until looked at |
| 12 | **Queue figures that will be quoted wrongly.** "A median of 3.58 years" pools every year since 2000. California shows 2 and 4 positions entered in 2022 and 2023 after 361 in 2021, with no note. Three totals for active capacity do not meet. | `/queues`, `/map?tab=queues` | Lab, venture | The one-project wait only | Mend: the recent years' wait in the headline; a note on California |
| 13 | **Privacy describes the review, not the public site.** "reviewer-1 to reviewer-8", "the site's owner ... knows whose link each label is", a cookie that "lasts until 17 December 2026" (checked: the date in `site/lib/reviewer.ts`). The audit calls it ready; no stranger had read it. | `/privacy` | Reporter, venture | First version: missed. Second version: C990-35 | Mend |
| 14 | **Two figures, one label.** 0.24 Wh and 0.10 Wh are both "energy per prompt" for the same Gemini prompt; some quotations are rows of tables copied whole. | `/ai-energy` | Reporter, venture | C990-22, the phone only | Mend if it opens |
| 15 | **Research that looks switched off.** "Today's finding" is of 17 December; a card headed "barely moved" over a chart that goes from 33 to 52 percent. | `/research` | Venture, lab | Noted, no row | Mend: the word "Today", and the card |
| 16 | **Two headline shares that mislead.** Storage: "the ten largest 18.1 percent" while one owner stands under three names; the page's own caveat calls it a floor. Companies: "Footprint MW" that does not add from its columns, and "Policy actions" 0 in all 50 rows. | `/storage?tab=owners`, `/companies` | Venture | C990-13 for the footprint | Mend: "at least" |
| 17 | **Ask may be shut by mid-morning.** USD 3 a day is about 70 questions for everybody, it cannot answer before 1 January, and its one stored answer carries a table name and a line of parameters. | `/ask` | Venture, lab | C990-15, ruling 5 | Samuel's ruling: raise the ceiling for the month or leave Ask out |
| 18 | **The tour walks into three shut doors** (the Digest, one event, grid conditions). | `/tour` | Venture | C990-28, the introduction only | Mend or leave out |
| 19 | **The calculator's defaults are an old machine.** An overhead ratio of 1.56 and a DGX H100 for a new 100 MW AI site feed the headline. | `/cost-of-power` | Lab | Missed | Mend: a new-build default |
| 20 | **Pages nobody has read are called ready.** The data standard and the data faults page: "A repository document drawn whole. Not yet read." | `/data/standard`, `/data/faults` | Reporter, venture | Its own words | Read them or hold them |

## Where the three disagree with the audit

- **Should not open though called ready:** the map (1), `/datacenters?view=grids` and `/cost-of-power?view=grids`
  until 3, 9 and 10 are mended, Generators (11), Privacy as it stands (13), the tour, the two explorer copies (a
  second address for one answer), Policy at its menu address (it opens on "license needed"), and the two unread data
  pages. The lab's lead would also hold `/demos/battery` until the film's sentence is mended (4).
- **Could open though held:** one part only. Two of three named the same thing as the best on the site: ERCOT's
  large load approved to energize against what is observed running (8,927 MW against 3,900 MW in a read), sourced
  to the operator. It could open under its own plain title, with the held list as one sentence at its foot.
- **The audit's sentence "none has a wrong figure"** is true of each figure against its table. It does not cover a
  page that disagrees with itself (11), a true figure with the wrong name (9, 10, 14), or a true figure that
  flatters (4, 16).

## What each would say to a colleague after ten minutes

- **Venture partner:** "It is a real data project with honest sourcing, not a mock-up ... But everything we would
  actually use it for, deals, the datacenter list, startups and the thesis tool, is shut for licensing, and what is
  open reads like its builder's notebook."
- **Lab energy lead:** "The prices and the ERCOT mechanics are right as far as I could check ... The large-load side
  claims more than it holds ... Use it for hub and zone price history and the ERCOT approved-against-running series,
  quote nothing else yet, and look again in a month."
- **Reporter:** "It is one Stanford student's energy data project with two faculty names on it, it does not say who
  pays, and it looks built largely by AI agents: the pages still carry their session numbers. The numbers I checked
  are sourced and dated and I found none wrong ... But I would not cite it yet."

## What this page cannot say

- Nothing here was seen on a screen. Items 1, 11, 12 and 16 rest on a read's figures; a person with the site open
  can settle each in a minute.
- The audit's pictures are still not in its branch. When they are, this list should be read again against them.
- Three readers are three opinions. At least two of them, without seeing each other, raised items 2 to 5, 7 to 10
  and 12 to 17; all three raised 4 and 10. Item 1 is one reader's, ranked first for what it would be if true.

## The audit's check, on the running pages (added 14:35 UTC, 22 December)

The launch audit's third version (`docs/reviews/launch-audit-2026-12-22.md` on `wip/c990-launch-audit`, commit
dc53dc4f9a) says it checked this list's twenty items on the running pages. What it reports, in its words where
quoted:

- **Item 1 is confirmed.** Its row C990-43: "The map gives a visitor 278 datacenters of a table held for a
  license", to be mended before the map opens. Its question 3 asks Samuel whether the map may show them and
  recommends no.
- **Item 15 is wrong in its second half.** The Research card headed "barely moved" is right for ERCOT, which it
  names: 38.8 percent in 2019 and 40.9 in 2025. (Which line the reader's 33 to 52 percent was, the audit does
  not say and I have not seen.) The first half
  ("Today's finding" of 17 December) is not withdrawn by the audit.
- **Item 19 does not hold.** The overhead ratio of 1.56 was decided on 29 November. It is a ruling, not an
  oversight; a stranger may still ask, and the page can say whose choice it is.
- **Item 11 is wrong in its second half.** Generators' -76.66 million is an old value in a note on a change, not a
  second answer; it goes with the audit's row C990-38 (workshop words on a page).
- **Four new rows and two questions came from this list:** C990-49 (the battery page), C990-50 (large load by
  grid), C990-51 (the map's queues) and C990-52 (queues), question 8 (Samuel's own paragraph on About: who pays,
  an address to write to, how much of the site AI agents build; item 2 here) and question 9 (may the menu leave
  out what is shut; item 7 here).

I did not see the running pages; this section reports the audit's check and changes nothing above it. The two
items that do not hold came from readers who saw a read's words and no page, which is the limit this page named.

One thing in the audit now rests on a figure of this window that has since moved. Its question 4 recommends
finishing the LNG report's named mends and having it read again. That was done at 14:28 UTC: the mended report
read alone by two new readers scored 7 and 7 (before: 7 and 8). See
`docs/reviews/review-2026-12-22-thesis-judgment.md`.
