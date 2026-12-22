# Large load: what chain 980 did with your rulings of 21 December 2026

Energy Research Warehouse (ERW). lab-desktop, window 3. Nothing here is on the site yet; window 1 lands it.

## In short

- **Q1, the grid view: ready for window 1.** 45 figures for 30 companies, each with its filing, and all 926 rows behind them
  with the 47 not-sure rows marked. A second fresh reader checked all 45 against the filings; about twenty wordings changed. The plan of 17 December would have shown wrong figures in 53 of 102 places, so the
  figures are now chosen by hand.
- **Q2, Duke's investor site: not read.** Its robots file allows it; its terms do not. They forbid any "software, tool,
  agent or other device" except an ordinary browser.
- **The skeptical read found real faults.** 18 rows of the table are mended, and one it lacked is added.
- **The 19 parents with no figure: seven have a public one** from a commission, a state agency or New York's load queue. No
  parent's investor site gave one.
- **"Where can a gigawatt go": data and spec ready.** Few utilities have signed one customer for a gigawatt or more; the
  list is below.

## Who has signed one customer for a gigawatt or more

From the utilities' SEC filings. A signature is not a connection.

| Utility | State | Customer | Megawatts | Filed | Note |
|---|---|---|---|---|---|
| NIPSCO | IN | Amazon | 2,800 | [May 2026](https://www.sec.gov/Archives/edgar/data/1111711/000111171126000045/nix-20260331.htm) | 2,400 approved by the state; the added 400 awaits approval |
| DTE Electric | MI | Oracle | 1,400 | [November 2026](https://www.sec.gov/Archives/edgar/data/936340/000093634026000174/dte2026eeipresentation11.htm) | approved by the state |
| Consumers Energy | MI | not named | 1,000 | [July 2026](https://www.sec.gov/Archives/edgar/data/811156/000081115626000028/cms-20260630.htm) | the filing says more than 1 GW |
| Kentucky Power | KY | TeraWulf | 1,000 | [October 2026](https://www.sec.gov/Archives/edgar/data/4904/000000490426000072/aep-20260930.htm) | not yet approved by the state |
| DTE Electric | MI | Google | 1,000 | [November 2026](https://www.sec.gov/Archives/edgar/data/936340/000093634026000174/dte2026eeipresentation11.htm) | approved by the state |

- Close, not signed for the load: a proposed campus at Piketon, Ohio (AEP Ohio, 10,400 MW; the customer has signed for its
  three power lines) and Digital Realty with Evergy (1,400 MW, a letter of intent).
- Google signed with Black Hills in Cheyenne, Wyoming, on 30 September 2026. The filings give the power plants, not the load.
- NorthWestern's 1,100 MW with Quantica in Montana is a development agreement, so it is not on the list (see 1 below).

## What the skeptical reader found

A reader with no knowledge of the work tried to break the table. I read each point again in the filed text before using it.

| Kind | Example |
|---|---|
| A stage misread | Exelon's 18,000 MW "committed" was held as signed. The deck says about 45% was. |
| A total read as one stage | Dominion Virginia's 51,000 MW "asked" is three kinds of signed letter added together. |
| An old figure still standing | Cheyenne's 1,800 MW "asked" was signed with Google in September. |
| A small new contract shown over a large old one | NIPSCO: 788 MW picked, a contract of 2,400 MW and more still in force. |
| The same load twice | AES's 1,200 MW is inside AES Ohio's 2,100 MW. |

- 18 rows changed, and one was added: NIPSCO's contract with Amazon grew to 2,800 MW in May 2026. Each change has its reason in a
  list kept beside the table on the data machine. The other faults were in the rule that
  picked figures, not in the rows.
- Not done: rows the view does not show were scanned, not read one by one; figures inside pictures were not read.

## The 19 parents with no figure in their SEC filings

| What was found | Parents |
|---|---|
| A public figure from a commission, a state agency or New York's queue | Avangrid, Berkshire Hathaway Energy, Central Hudson, Edison International, National Grid, Tampa Electric, Xcel |
| Only figures the warehouse holds as internal | Entergy, Eversource, Puget, TXNM |
| None | Algonquin, American States Water, Chesapeake, Hawaiian Electric, MGE, OGE, UGI, Unitil |

- The figures are in `docs/state/c980/large_load/beyond_sec_rows.csv`, each read against its sentence. Four are marked as not
  the parent's own load: two are other owners' load, one is a tariff's limit, one is a size limit.
- Their own sites: nine refused the request or sent it to a sign-in or a bot check, and one did not answer. Two sites' terms
  could not be read. Of the seven whose terms I read, six forbid automated reading, or copying, or any use but personal and
  non-commercial. Edison allows reading, but its downloads are for "non-commercial, personal use", so I took none
  (`parents_terms.csv`).
- Commissions: Pennsylvania's docket on large loads lists no filing by UGI. New York's case page lists its 140 documents
  by script, so they were not read. Hawaii's document site did not answer.
- One slip: Xcel's home page forwarded my request to its customer site, whose robots file I had not read. One page, not used.

## For your ruling

1. **NorthWestern's 42 rows (Q4).** Its 10-Q of 5 November says it is "working with Atlas and Quantica to execute electric
   service agreements". So a development agreement is not yet an agreement for service. I advise moving them from signed to
   being studied. Until you say, they stay as they are, marked not sure.
2. **NextEra's 16,500 MW (Q5).** In April it said it was chosen to build 9.5 GW of gas plants for the same Texas and
   Pennsylvania projects. The figure looks like power plants, not load. I advise taking it out. It is not shown.
3. **Edison's presentations.** Is the ERW's use "non-commercial, personal"? I assumed not.

## One thing to know about the checks

`held_public.py`, the check that no held table is published, does not look in the folder that holds this table
(`warehouse/output/analysis_internal/`), and it never reads files under `runs/`. Both pass with exit 0. It nearly let two
lists that name rows of this table into the public repository; they were caught before any push and are kept off it. Window 1
should mend the check (landing row C980-3).
