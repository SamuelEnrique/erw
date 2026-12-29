# The policy monitor: what is collected, from whom, and what a model reads into it

Tables: `policy_actions`, `policy_reads`, `policy_action_tags`, `large_load_rule_reads` Also: `policy_reads_evidence` (session 2960).

The policy monitor (`/policy`, in review) follows what federal regulators, state utility commissions and grid
operators do that moves the US energy system: rules, proposed rules, notices, orders and open proceedings. **Scope:
federal regulators, state commissions and grid operators only. There is nothing municipal in it**: no city or county
permit, zoning case or local hearing is collected, and a row whose shown words hold one is kept out of every file.

This note is the method of the whole monitor as it stands after session 157 (8 October 2026). The tag rule has its
own note ([`policy_action_tags.md`](policy_action_tags.md)); the block on `/cost-of-power` that shows some of the
same rows has its section in [`datacenter_cost.md`](datacenter_cost.md), "Rules in motion".

## 1. What is collected, from whom, how often

| Table | What a row is | From | How often |
|---|---|---|---|
| `policy_actions` | a rule, proposed rule or notice in the Federal Register, or a news release | the Federal Register's API for DOE, FERC, EPA, the NRC, the Bureau of Land Management, Interior and, since session 157, the Treasury and the IRS; the NRC's and DOE's news feeds; the news pages of the Texas and California commissions | every day (`warehouse/connectors/policy_sources.py`) |
| `policy_reads` | a model's impact read of an action rated 5 or more | the action's own text | every day (`warehouse/policy/reads.py`) |
| `policy_action_tags` | an action and one of four tags | a written rule over `policy_actions` | when the rule or the table changes |
| `large_load_rules`, `large_load_rules_internal` | a proceeding or an order on large loads, interconnection or transmission cost, with a sentence that is literally in a saved document | FERC and ten state commissions | every day since session 157 (`warehouse/connectors/policy_monitor_refresh.py`); first collected by hand in session 154 |
| `large_load_rule_reads` | a model's one-line read of such a row | the row's sentence and the saved text around it | when a session runs it |

EPA, BLM, Interior, Treasury and IRS documents are kept only when they name an energy subject; routine paperwork
(information collections, meeting notices, FERC's combined notices of filings) is left out. A Treasury or IRS
document must name the subject in its title or abstract by a narrower list of words (energy, electricity, fuel,
renewable, solar, wind, nuclear, hydrogen, carbon, oil, natural gas, coal, battery, critical minerals): the wider
list let in a home loan data rule on the word "utility". On 8 October 2026 the two agencies add **8 rows, all the
IRS's** (the section 45Z clean fuel credit, the section 45 and 45Y inflation factors, dyed fuel refunds, tribal
entities).

## 2. The printed text of a Federal Register action, read once

The Register's record of a document (its API) gives a title and, for most agencies, an abstract. **A FERC notice has
no abstract in the record** (834 of the 839 FERC notices held on 3 October), and a notice's title is often only the
applicant's name. Session 154's audit found the consequences: the place missing, a title cut short, a state read off
a company's name, tags empty, and the scorer rating a title. Since session 157 the connector reads each document's
**printed text** (the record's `raw_text_url`, plain text) **once**:

- It is kept by document number in `warehouse/raw/policy_sources/fr_text/` and never asked for twice. A run asks
  only for documents it does not hold: in that store, or already read in the table held (the runner has no raw
  store; the table carries what was read in `text_status`, `text_read_at`, `first_paragraph`, `place_words`).
- **`first_paragraph`**: the document's SUMMARY where it has one, else the first paragraph under its title (with the
  lettered items that follow a paragraph ending in a colon), at most 1,500 characters. Page marks, running heads,
  rule lines, footnotes, a notice's own date line and the heading's lines are not paragraphs.
- **The title rule.** The record cuts a title short when it ends at a semicolon ("Gulf South Pipeline Company,
  LLC;") and the printed title begins with the same words and goes on; the printed title is then taken and
  `title_register` keeps the record's. Two rows of the table (2026-17632, 2026-17825). A printed heading that merely
  adds a line is left.
- **The place rule** (`states`). The place is read from the title, the abstract with the Register's topics and the
  first paragraph, after taking out what is not a place: (1) a company's name, a run of capitalised words ending in
  a company word, and the short name the document gives it in brackets ("Texas Eastern Transmission, LP (Texas
  Eastern)"); (2) the applicant named in the title before "; Notice", unless it is a public body, whose name states
  its place ("City of Chignik, Alaska"); (3) a postal address: a state followed by a ZIP code, a state in a
  street's name, Washington, DC, Rockville, Maryland; (4) a river, county, city, falls, lake or valley that carries
  a state's name, and a county in a list of counties ("Washington and Greene Counties, Pennsylvania"). **Where those
  three name no state**, the place is read from `place_words`: the first sentence in the opening 8,000 characters of
  the printed text that places something in a county, parish or borough of a state, or says a facility or project
  "is located" in one. A state agency's name ("the New Hampshire Department of Environmental Services") counts.
- **Tested on the saved real documents of both audit samples** (87 Register documents, `tests/fixtures/session157/`):
  the table held 54 of the 87 places as the document states them; the rule gives 85. The two it does not reach are
  rows whose state stood only in a company's name and which the audits had counted right for that reason.
- On the table of 8 October (1,637 Register rows, every one with its printed text read): 683 of the 1,605 rows held
  before change their `states` (582 gain a place, 76 change, 25 lose a state that stood only in a name); 1,012 of
  those 1,605 name a place, against 455 before; 175 rows take it from `place_words`. One row has no first paragraph
  (a document that opens a separate part of the Register, with a cover before its heading). The sector tag
  "hydrogen", which the keyword rule read off "hydrogen chloride", stands on 1 row, against 6.
- **Requests.** One request every two seconds by default, at most 300 a run (`--text-pause`, `--max-texts`), and it
  stops before each ceiling. **The Register's own limit is honoured.** In the session's first trial the connector
  asked at about one request a second, and after about 450 requests the Register answered **HTTP 429** (too many
  requests) to 170 in a row over two minutes while the loop, as first written, kept asking at the same pace. That
  was a fault of the first version and is fixed: an HTTP 429 is waited out as its `Retry-After` says (120 seconds
  where it names none, 300 at most), the pace is halved, the one document is asked for once more, and a second 429
  ends the asking for the run. A 429 is never written to a row. A redirect is never followed and an answer that is
  not a printed document is not kept (the Register sends unwanted automated requests to a check of its own). An
  address that holds an e-mail address is not requested. The User-Agent names the project and its repository and
  holds no person's address.
- **The Register's terms.** Its `robots.txt` (retrieved 2026-10-08T09:17:28Z, sha256
  `6c180c52aac5e205b870c129f0edc466413fe32eeefea40fefcde42464e8ba62`) reads, in whole: "User-Agent: * Disallow:
  /documents/current Disallow: /documents/email-a-friend Disallow: /articles/search Disallow: /documents/search
  Disallow: /public-inspection/search Disallow: /regulations/search Disallow: /my/ Disallow: /auth/" (and its
  sitemap). The API (`/api/`) and the printed texts (`/documents/full_text/`) are not among them. No page of terms
  of the Register was read: its developers page answered HTTP 302 to `unblock.federalregister.gov`, which was not
  followed, and one guessed address answered 404.

## 3. What a model reads into an action, and that it is a model's

Three fields of `policy_actions` and every field of `policy_reads` are **a model's**, never a regulator's, and the
page marks them so ("model's read"; the hover names the model).

- **The score** (`significance` 0 to 10, `sector`, `why`): the news scorer and its rubric
  (`warehouse/news/rubric.md`), given the action's title and a summary. Since session 157 the summary is the
  abstract, else the first paragraph of the printed text, else the status line, and one line is added to the
  scorer's instructions: "When the summary is empty, say what the title says and no more: do not infer what the
  document decides, whom it affects or why it matters from a company's name, an agency's name or a docket number,
  and choose the sector only from words the title itself holds."
- **The impact read** (`policy_reads`): for an action rated 5 or more, a model reads the action's own text (the
  printed text from its SUMMARY on, at most 9,000 characters; a release's own page) and returns what changes, who
  is affected (sectors, grid operators, states), the direction of the effect on supply, demand, prices and
  buildout, the timeline and a two-sentence plain read, each with one to three quotations. **A field is kept only
  if every quotation is found word for word in the text** and every number in it stands in the text read.
- **Three corrections of session 157**, in the reader's prompt and held by code (`reads.enforce`): a state only
  where the action applies (not an address, a filing room or a company's name: the place rule above is run on the
  text); a price direction of up or down only where the text speaks of prices, rates or bills; a sector only if its
  own keyword stands in the text read.
- **Why `what_changes` was blank in 55 of the 234 reads.** In 29 the field held a number that stood in the text but
  not in the field's own one to three quotations, and the check asked for the quotations; in 26 a quotation was not
  found word for word, most often for the Register's own typography (quote marks printed as two grave accents and
  two apostrophes, footnote marks, a word broken at a line end). The check now accepts a number that stands in the
  text read (and notes it), and reads the print's marks as a model copies them. After the recheck `what_changes` is
  blank in 12 of 234 and `plain_read` in 6 (39 before).

## 4. The recheck of session 157: what was made again from the source text, and what was not

On 8 October 2026 the model's fields were made again from the source text, in the owner's order of priority, under
a cap of USD 6.00 with the stop at USD 5.50 before each call (`warehouse/policy/recheck.py`; the record of every
changed value is `warehouse/policy/eval/recheck_s157_changes.csv`, 3,790 lines of before and after).

| What | Rows | Rechecked | Not rechecked | Source not reachable |
|---|---|---|---|---|
| Impact reads | 234 | 226 | 8 | 0 |
| Scores of Register actions that had been rated on a title alone | 853 | 853 | 0 | 0 |
| Scores of the other Register actions | 762 | 100 (the newest) | 662 | 0 |
| Scores of news releases | 238 | 0 | 238 | 0 |

- **Every row says which it is**: `policy_reads.recheck` and `policy_actions.model_recheck` hold "rechecked" (with
  the time), "not rechecked" or "source not reachable". An action first scored after the session with a summary or
  a first paragraph reads "scored on the source text"; a read first made after it, "read with the corrected reader".
- **What is not rechecked, and why.** The 8 reads are of releases of the Texas Governor's office listed on the
  commission's news page: that office is neither a federal regulator, a state commission nor a grid operator, and
  its site was not requested. The 238 news releases' scores: a release's text is not held, and fetching it was not
  a pull the session was given. The 662 other Register actions: the money did not reach them (they had an abstract,
  so their first score already rested on the source's own summary).
- **What changed.** Of the 953 scores made again, the rating changed in 667, the sector in 414. The actions that had
  been rated on a title alone rose from 1.91 to 2.99 on average; the 100 others, given the same summary as before,
  from 3.29 to 3.49 (the model is a newer one than most first scores used, so part of every change is the
  model's). **123 actions rose to 5 or more and 8 fell below it**: 352 actions are now at 5 or more, 124 of them
  without an impact read, which the daily reader will make. A reader of this page should know that a rating of 5 on
  a notice of application for a short gas lateral is the scorer's, by a rubric written for news.
- The reads' fields that changed, of the 226: states in 32 (most often a state taken out), sectors in 140, a price
  direction in 148 (most from blank to "unclear").
- **Spend: USD 5.3003 in the ledger for 273 calls** (226 reads USD 3.0577; 47 scoring batches USD 2.2426), and up
  to five further read calls that were paid for and lost to a fault (bounded at USD 0.11; see the session report).

## 5. The audit: 100 actions against their source documents

Sessions 154 and 157 each drew 50 actions by a stated seed (`random.Random(154)` and `random.Random(157)` over the
sorted ids, the second from those not in the first), saved before any fetch, and checked every field against the
source document: by code where code can settle it, by reading where it cannot. Every source was reachable. The
record is `warehouse/policy/eval/audit_s154_*` and `audit_s157_*`; the tools are `warehouse/policy/audit/`.

| Field | Errors in the new 50 | Errors in the 100 |
|---|---|---|
| date | 0 of 50 | 1 of 100 (1%) |
| agency | 1 of 50 (2%) | 2 of 100 (2%) |
| title | 0 of 50 | 1 of 100 (1%) |
| abstract | 1 of 50 (2%) | 2 of 100 (2%) |
| docket | 1 of 50 (2%) | 1 of 100 (1%) |
| action type, RIN, document number, source, address, status | 0 each | 0 each |
| **states** | **20 of 50 (40%)**: 17 missing, 3 wrong | **40 of 100 (40%)**: 35 missing, 5 wrong; 40 of the 66 whose document names a place |
| **sector tags** (the connector's keyword rule) | **28 of 50 (56%)** | **47 of 100 (47%)** |
| sector (a model's) | 5 of 50 (10%) | 8 of 100 (8%) |
| why (a model's) | 4 of 50 (8%) | 8 of 100 (8%) |
| significance (a model's) | 1 of 50 off the rubric | 2 of 100 |
| the read's price direction | 1 of 6 reads | 2 of 15 reads |
| the read's sectors; states | 0; 0 of 6 | 1; 1 of 15 |
| the read's other fields | 0 | 0 |

A rate on 50 or 100 rows is a small sample: 40 in 100 is 40 percent, about 31 to 50. These are the rates of the table
**as it was held on 3 October**, before the fixes: the fields copied from the Register are sound, the derived ones
were not. What the fixes do to them: of the 40 place errors, 33 are Register rows, and the place rule now gives all 33
as the document states them, while 2 rows that had been right only by a company's name lose their state (section
2: 85 of 87 right, against 54); the other 7 are news releases, whose text the connector does not read. 25 of the new sample's 28 tag errors are already changed by session 154's rules; the tag "hydrogen" read
off "hydrogen chloride" is fixed in session 157. The model's fields were made again as section 4 says.

### The same 100, read again after the recheck (session 164)

On 9 October 2026 the same 100 rows were read again as they stand in the table and in the live set
(`warehouse/policy/audit/audit_recheck_s164.py`; no request and no model call). A value that had not changed keeps
its finding. A changed `states` is set against the place the document names (`audit_states_truth.csv`). Other
changed values are settled by code where code can (a summary the audit recorded cut at 500 characters, a read that
now claims no direction, an empty field) and otherwise were read again by session 164's agent against the row's
title, summary and first paragraph, or the spans a read kept: 127 values, each with the words it rests on, in
`warehouse/policy/eval/audit_s164_judgments.csv`. An error is a value classed wrong, missing, not in the source,
unsupported or contradicted; a judgment (every significance; a kind read off FERC's project docket) is not counted.

| Field | Errors before | Errors now | What changed |
|---|---|---|---|
| date | 1 | 0 | the day in Washington |
| title | 1 | 0 | completed from the printed document |
| abstract | 2 | 0 | "NO X" is NOX |
| agency | 2 | 2 | two releases of the Texas Governor's office still carry the agency PUCT |
| docket | 1 | 1 | the Register's own record leaves out two ids |
| action type, RIN, document number, source, address, status | 0 each | 0 each | |
| **states** | **40** | **9** | 33 fixed from the printed text; 7 news releases still lack their place; 2 that were right only by a company's name lost it |
| **sector tags** (the keyword rule) | **47** | **2** | 45 fixed; 2 documents name their sector only in their text |
| sector (a model's) | 8 | 0 | all 8 were among the 50 rows rechecked |
| why (a model's) | 8 | 3 | 7 fixed; 1 not rechecked (a news release); 2 new in the rechecked lines |
| the read's price direction | 2 | 0 | both now claim no direction |
| the read's sectors; states | 1; 1 | 1; 1 | both old ones fixed; one new each ("transmission" from a company's name; New York dropped) |
| the read's other fields | 0 | 0 | |
| **All 1,850 checks** | **114 (6.2%), in 69 rows** | **19 (1.0%), in 18 rows** | copied or rule-made fields 94 to 14 of 1,400; a model's fields 20 to 5 of 450 |

Of the 100 actions, 50 had their score, sector and why made again from the source text (all 50 lines changed, 24
sectors, 36 scores: 34 up, 2 down, 5 across the line of 5) and 50 did not (37 Register actions the money did not
reach, 13 news releases). Of their 15 reads, 13 were rechecked. The two new errors in `why` are a line that calls
"small" a header "capable of wheeling up to 5,000,000 dekatherms per day" and a line that names a state the text
does not. A rate on 100 rows is a sample: 19 in 1,850 is 1.0 percent, about 0.6 to 1.6.

## 6. The tags

Four tags say which actions touch what a large load cares about: `large_load`, `interconnection`,
`transmission_cost`, `tax_credit`. A written rule that code applies (`warehouse/config/policy_tag_rules.json`,
**version 3**); no model reads a row. Version 3 keeps version 2's terms, exclusions and listed dockets unchanged,
reads the first paragraph of the printed text beside the title and the abstract, and counts the Treasury and the
IRS among the agencies in scope. An action whose title, abstract or first paragraph holds a municipal phrase is
never tagged. **The page applies the same file** to the rows it reads (`site/data/policy/tag_rules.json` is a copy,
byte for byte, and a test holds the Python rule and the page's rule to the same cases), so a new action is tagged
the day it arrives.

On the table of 8 October (1,875 actions): **22 actions carry a tag, 38 tag rows**: large load 13, transmission cost
12, interconnection 8, tax credit 5. Before (version 2 on 1,843 actions): 14 actions, 30 rows, no tax credit. The
eight new ones were each read: five IRS documents on the section 45, 45Y and 45Z credits, and three FERC notices
of gas pipeline projects whose first paragraph says the gas is for a data center's power plant.

## 7. The state commissions and FERC: the daily refresh, each regulator's terms, and what refuses

Each day, by plain request, the step asks each regulator's own open list for what is new in the dockets held and for
new dockets on four topics (large-load interconnection, large-load tariff, transmission cost allocation,
interconnection reform). A new row holds the regulator, the docket, the date, the status as worded, the address and
**a sentence that is literally in a saved document; where the list gives only a filing's title line, that line is
the sentence and the row says it is cut from the docket list. No model writes or shortens it.** Ceilings in the step
itself: **120 requests a day in all, one a second to a host**, and it stops before them. It is a soft step under
`warehouse/health.py`: a regulator's failure is recorded and never stops the run or the other regulators. **A
regulator that refuses a plain request is not requested at all.** `warehouse/config/policy_monitor_feeds.json`
names each list; the page shows a refusal's reason on hover (`site/data/policy/refresh.json`).

| Regulator | List asked each day | Its terms, word for word |
|---|---|---|
| Federal Energy Regulatory Commission | the Federal Register's API (rows carry the printed copy's address at govinfo.gov) | none read: **every ferc.gov page answers a browser check and is never requested** |
| Public Utility Commission of Texas | the Interchange filing list of each docket held, and the docket search by case style | "Although the content of PUCT web sites is available to the public, certain information on the PUCT web sites may be trademarked, service marked, or otherwise protected as the PUCT's intellectual property, and all PUCT content is protected by federal copyright laws." |
| **Virginia State Corporation Commission** | **not asked since 10 October 2026** (asked daily from 8 to 9 October: the docket search's case list and a case's document list) | "Information on the SCC website is public and should not be used for commercial purposes beyond its intended public availability. Permission is granted to make fair use of the contents of the SCC website. Attribution of the source of the information is encouraged." (read for the first time in session 157; its class is left "not quoted" until the owner rules). **Paused** (session 172, the owner's ruling of 9 October 2026): the commission's robots file ends `User-agent: *` / `Disallow: /`, so the step sends the commission nothing while `warehouse/metadata/paused_sources.csv` holds the `vascc` row (`docs/methods/vascc_pause.md`; the permission request to send is `docs/reviews/scc-permission-email.md`) |
| Indiana Utility Regulatory Commission | the weekly orders page | "Except as may otherwise be allowed by law (including but not limited to the Indiana Access to Public Records Law), the viewing, printing, or downloading of any content, graphic, form, or document from the Portal grants you only a limited, nonexclusive license for use solely by you for your own personal use, and not for republication, distribution, assignment, sublicense, sale, preparation of derivative works or other use." |
| Pennsylvania Public Utility Commission | each docket's page | "Persons requesting copies of public records maintained by the Commission must submit a written request to the Commission's Open Records Officer." |
| Georgia Public Service Commission | the docket's list of filings | "Request in writing by any person pursuant to the Georgia Open Records Act, O.C.G.A. Section 50-18-70, et seq." (and every page's footer, "All rights reserved.") |
| Arizona Corporation Commission | the eDocket record of each docket held | "In other words, much of the information you disclose to us becomes a matter of public record as required by law." |
| Oregon Public Utility Commission | the eDockets docket summary | "Most information collected by state government is assumed to be open to the public unless specifically exempted." |
| California Public Utilities Commission | the decisions list of each proceeding held | "In general, information presented on this web site, unless otherwise indicated, is considered in the public domain. It may be distributed or copied as permitted by law." |
| **Public Utilities Commission of Ohio** | **not asked** | none read. "Not refreshed: the commission's document viewer (dis.puc.state.oh.us/ViewImage.aspx) answers with a Google reCAPTCHA, and its main site puco.ohio.gov answered 404 to six plain requests on 8 October 2026, so no terms page could be read; the daily step requests neither host." |
| **Illinois Commerce Commission** | **not asked** | "Information collected and received through the Illinois Commerce Commission web site may become public record and therefore subject to disclosure under the Illinois Freedom of Information Act." Not refreshed: a docket's own page answered "Please, no robots or crawlers beyond this point." and a CAPTCHA; the daily step requests no page of the commission |

Each quotation's page, retrieval time and sha256 are in `warehouse/config/large_load_rule_terms.json` and the feeds
file. By those terms a regulator's rows are in the public table with their sentence (California, Oregon, Arizona,
Pennsylvania, Illinois) or in the internal one, where the page shows the row's facts, its link and the model's
read and never the regulator's sentence (Texas, Indiana, Georgia, and FERC, Virginia and Ohio until their terms are
ruled on): session 154's rule, unchanged. Also never requested: misoenergy.org (MISO is paused), scc.virginia.gov (Virginia's commission is paused since
10 October 2026, `docs/methods/vascc_pause.md`), PJM's Data Miner
and API, Arizona's two document hosts (HTTP 500; a certificate fault), Indiana's portal (a sign-in form).

The trial of 8 October: 55 requests of the 120, 5.4 MB, nine regulators asked, **no new row** (the lists had been
read by hand the same night). The first run on GitHub's runner, 8 October 2026 at 15:14 UTC: 39 requests of the 120,
5.3 MB, no new row, no regulator failed, two not requested (`warehouse/metadata/run_status.csv`).

### Ohio and Illinois: each host's robots file, read in session 164, and why no filing was requested

Session 164 was to read the public PDFs of the filings that Ohio's docket cards and Illinois's minutes name. Before
the first document of a host its `robots.txt` was saved and read (9 October 2026, 00:41 UTC;
`warehouse/raw/large_load_rules/D/raw/robots/`, hashes in `warehouse/config/large_load_rule_terms.json`). **No
document was requested from either host**: 0 of the 400 allowed.

- **Illinois Commerce Commission**, `https://icc.illinois.gov/robots.txt` (329 bytes), its first rule, word for word:
  "User-agent: *" "Disallow: /". Four robots are then named and allowed (Elastic-Crawler, Elastic,
  SiteimproveBot-Crawler, SiteimproveBot). Every path of the site is closed to this project's script, the minutes,
  the agendas and the terms page with it. **Session 154 had asked this host 80 times without reading the file** (the
  nine Illinois rows and the terms quoted above rest on those pages). The rows are kept as they are and marked as
  before; whether they stay, and whether a person may fetch the filings by hand, is the owner's to rule.
- **Public Utilities Commission of Ohio**, `https://dis.puc.state.oh.us/robots.txt` (1,045 bytes): one group of 40
  named robots and "Disallow: /". Among the names, word for word: "User-agent: anthropic-ai", "User-agent:
  Claude-Web", "User-agent: ClaudeBot" (and GPTBot, ChatGPT-User, CCBot, PerplexityBot, Scrapy and others). The file
  has no rule for other robots. This project's requests are made by an AI agent built on Anthropic's Claude, and
  what they fetch is read by a Claude model: a rule that names the asker is not got round by a request that carries
  another name, so no document was asked for (`ASKED_BY` in `warehouse/connectors/large_load_filings.py`; only the
  owner empties it). **Session 154 had asked this host 42 times for docket cards without reading the file.** The
  commission's own site still answers 404 to a plain request (`puco.ohio.gov/robots.txt`, its privacy notice, and
  `ohio.gov/robots.txt`, 9 October 2026), so **Ohio's terms are still not read** and nothing can be said of reuse.
- What each host's terms say about reuse: Illinois's privacy page (read in session 154) speaks of public records and
  disclosure and states no rule on reuse; Ohio's could not be read. Neither was read again in session 164.

So Ohio's 10 rows still hold the docket card's line and Illinois's 9 the minutes', agendas' or list's, with no page
for a docket card or an agenda. No model read anything in session 164 (USD 0.00 of the cap of USD 5.00).

## 8. What the page reads

`/policy` reads `policy_actions` and `policy_reads` from the live set, and five files under `site/data/policy/`
that `warehouse/derived/policy_monitor_site.py` builds without a request or a model: `tag_rules.json` (the rule),
`action_tags.json` (the tags the Python rule gives, with the first paragraph of an action tagged from it),
`grids.json` (the names by which a document names a grid operator; MISO shows "paused while terms are reviewed" and
no row), `state_rules.json` (every proceeding and order held, with the grid it is under) and `refresh.json` (each
regulator's list, whether it is asked, the reason if not, and the last run). The daily run rebuilds the last three
after the refresh step and **never writes a thinner file**: without the tables nothing is written, a file with
fewer rows or reads than the one held is refused, and a file that would only change its build time is left. No
page live when this was written reads any of these tables or files.

### The first view, "Every action, scored" (session 164)

The first view lists every action of `policy_actions`, scored. Until session 164 a paragraph of method stood under
its lead; a page face carries no method, so each of its three sentences is now the hover of the words of the lead it
explains, and all three stand here, word for word:

- On "scored for significance": Significance uses the same rubric as the news digest.
- On "read for its impact": An impact read is written by a model from the action's own text, and each field is kept only when the exact words it rests on are found in that text; a blank field was dropped for that reason.
- On "FERC": FERC's own pages cannot be read automatically, so FERC appears through the Federal Register.

**The Tag filter and the chips (session 164).** The second view's windows end at thirty days, and the newest tagged
action can be older (on 9 October 2026 the newest of the 22 was of 4 September), so no tag chip could be seen there.
The first view holds the whole table, so it has a seventh filter, Tag, kept in the address (`/policy?tag=large_load`,
`interconnection`, `transmission_cost`, `tax_credit`, or `tag=any` for every tagged action). A tagged row shows a
chip a tag under its title; a chip's hover names the rule's version, the term that matched and the field it matched
in. The tags are the one rule's (section 6): the rule applied to the row as the view reads it (its title and its
docket), united with the tags the warehouse's run gave from the summary and the printed text
(`site/data/policy/action_tags.json`). Choosing a tag lifts the view's significance floor, so no tagged action is
hidden by it. `site/scripts/check-policy-tags.mjs` sees each of the four chips on a real row in a real browser.
The table `policy_action_tags` is not in the live set and the page does not need it there.

## 9. Limits

- A docket system cannot be proved complete from outside; the refresh searches for new dockets only where a list
  can be searched by a plain address (Texas, Virginia, FERC through the Register). Ohio's and Illinois's rows are
  as session 154 left them: session 164 read each host's robots file and requested no filing (section 7).
- 900 scores are still not rechecked against the source text (662 Register actions, 238 news releases whose text is
  not held), and each row says so.
- The place is what the document's own opening words name: a notice that names its place only deep in its text, or
  only in a company's name, has none.
- News releases are scored on their titles and their places are not read from their text.
- A rating, a sector, a why and every field of a read are a model's. The quotations hold a read to its text; they do
  not make it a regulator's statement.

## 10. The page as it stands (session 332, 20 October 2026)

- **Every action's significance is a checked number**: the score in the table's last column carries its key
  (`event|policy_actions|<id>|significance`) and `check-values` reads it again from `policy_actions`; `/policy` is in
  its list since session 332.
- **The filters** (agency, type, sector, state, tag, significance, date) have their Reset; the significance floor
  starts at 5, the score from which an action is read for its impact.
- **Downloads** (session 332): under both views, `policy_actions` and `policy_reads` as the live set's CSV with a Python
  and a Stata reader of that CSV (session 328's shared line). `policy_reads_evidence` (the evidence spans, outlet text)
  is internal and is not offered.

## 11. What a read cites, and the filter for large loads, interconnection and tariffs (session 469, 21 October 2026)

- **The significance score, as it stands.** Every action of `policy_actions` is scored 0 to 10 by the news scorer and
  its rubric (`warehouse/policy/score.py`, importing the system prompt, schema and model choice of
  `warehouse/news/score.py`; the rubric is `warehouse/news/rubric.md`), as section 3 says; an action of 5 or more is
  read for its impact. On 21 October 2026 at 09:57 UTC the live set held 1,926 actions, every one scored: 377 at 5 or
  more (each with a read) and 70 at 7 or more. The score on the page is a checked number since session 332
  (`event|policy_actions|<id>|significance`, read again by `check-values`; section 10).
- **What a read cites.** Under each read, in the row a reader opens, one line says which figures the read states and
  that each stands in the action's own text (the field is kept only then, section 3), or "No figure: this read states
  no number"; a read naming one of the ERW's tables would be shown with it. The function is `site/lib/policyreads.ts`
  (`citeOf`); the review that ran it over every read is `docs/reviews/policy-impact-reads-2026-10-21.md`: of 385 reads,
  255 state figures from the action's text, 130 state none, 0 cite an ERW table. Dates, years, times, dockets, order and
  section numbers, numbered things and model names are not figures; a number in words is not read. The line computes
  no figure, so it carries no `check-values` key: the figures are the read's own words.
- **The filter.** The Tag filter has one more choice, "Large loads, interconnection or tariffs"
  (`/policy?tag=loads_interconnection_tariffs`): an action carrying any of the rule's `large_load`, `interconnection` or
  `transmission_cost` tags. "Tariffs" are the `transmission_cost` tag (transmission rates, formula rates, transmission
  service rates, network upgrades, cost allocation), the charges a tariff sets; tax credits are not in it. Not chosen,
  the page is as it was; chosen, it lifts the significance floor as any tag does.

## 12. Paused sources, said in place (session 2401, 23 October 2026)

- **What is paused.** `warehouse/metadata/paused_sources.csv` is the record of the publishers the ERW never requests:
  MISO since 4 October 2026 (its terms forbid automated access; the closing ruling of session 89) and the Virginia State
  Corporation Commission since 10 October 2026 (its robots file disallows every automated request; the ruling of
  9 October 2026, session 172; `vascc_pause.md`). Only a person adds or removes a row. The daily refresh asks
  `iso_prices.paused()` before every request and sends a paused publisher nothing; its rows already held stay as they are.
- **How the page knows.** The site builds its own copy, `site/data/policy/paused.json`, from the CSV before every build
  (`site/scripts/build-paused.mjs`, in `package.json`'s `prebuild`): the key is the record's scope (`miso`, `vascc`), as
  `refresh.json` keys its regulators and `grids.json` its grids. Until this session the page knew only MISO, by its own
  rule, and `refresh.json` (the data machine's file) marked the Virginia commission `refreshed: true`, so the page said
  nothing of its pause; the record, not the refresh file, decides now.
- **How the page says it.** In both views, a line under the lead: "N sources paused: MISO, paused since 4 Oct 2026;
  Virginia SCC, paused since 10 Oct 2026", each mark with the record's reason, day, ruling and condition on hover. In
  "What changed this week", the agency chip of a paused regulator carries the mark "paused since <day>" in place of any
  refresh mark (the pause stands before "not refreshed" or "in part"), and so does the grid chip of a paused operator;
  a paused agency chosen with nothing in the window shows the mark's words before "none in this window", never the
  count alone. In "Every action, scored", a paused regulator with an agency code in `policy_actions` would read
  "<code> (paused)" in the Agency filter, with the words "paused: the rows held stay, nothing new is read" when chosen
  (today no paused source has rows in that table: the Virginia commission's rows are dockets of the week view).
- **What does not change.** MISO's chip and its empty state keep the page's own words, "paused while terms are
  reviewed" (`site/lib/rules.ts`), with the record's mark beside the chip. No row is deleted or hidden: the 18 Virginia
  dockets of `state_rules.json` are listed whenever their dates fall in the window. Lifting a pause is deleting its row
  of the CSV; the next build drops the mark.
- **Checks.** `site/scripts/test-policy-week.mjs`, section 12: a paused regulator's mark and hover, the other bodies
  unchanged, the refresh mark standing when there is no record, the line's words, and that the committed
  `paused.json` is the CSV's rows as the build writes them.

## 13. What is keyed, and what the page counts itself (sessions 2400 to 2404, 23 October 2026)

- **Two counts carry a check key** (`site/components/Num.tsx`; `check-values` reads each again from the live set): the
  first view's total beside the filters, "N of **M** actions" (`event_count|policy_actions|all`, every row of
  `policy_actions`), and the week view's foot, "**R** actions and D dockets held for thirty days"
  (`event_count|policy_actions|since|<first day>`, every row dated the window's first day or later, before the page's own
  drop). The checker gained the kind in session 2400 and reads `/policy?view=week` since then. The significance score
  of every action is keyed since session 332 (section 10).
- **Every other count is the page's own and says so on hover**: the filtered count beside the total, the week view's
  "N actions" and "of M", the chart's cells and totals, the count beside each agency's heading. Each is counted in the
  browser from the rows the server read and changes with every click, so the checker, which reads the server's page,
  cannot recompute it; its hover names the window, the filters and the table it was counted from.
- **The read's "Figures" line carries no key** (section 11): the figures are the read's own words. The dockets' count
  and build day are the site's file's, not the live set's.
- **The paused sources** are section 12. **At 390 px** every table of both views is in its own scroll container, and the
  table of every action has a caption for a screen reader (session 2403). The pass of 23 October counted the hovers a
  keyboard cannot reach (a `title` on a span): 17 on the first view and about 150 on the week view; each hover's
  sentence also stands in this note (session 164's rule), and whether the spans should take focus is left to the owner
  (session 2403's report).
- `docs/reviews/policy-figures-2026-10-23.md` has one row a figure, with its key or why none, and its hover before and after.

## 14. The precise fields of an action (session 3056, chain 166)

Since session 3056 each action carries, beside its own columns, fields read by `warehouse/policy/fields.py` from the
Register's record of the document (its agencies, `effective_on` and `comments_close_on`) and the document's text (the
printed text of a Register document, read once; a release's title and feed summary). No model is called. A field the
record and the text do not state is empty: a date or a figure is never estimated.

- **body**: the issuing body at the level a reader filters by. The record's most specific agency (a bureau before its
  department: BOEM, OSMRE, BSEE and BLM, not "Interior"); without the record, the docket's own prefix (`BOEM-`,
  `SATS No.`, `BSEE-`); a governor's release listed on a commission's page is "Texas Governor" (or California's).
- **instrument**: rule, proposed_rule, order, guidance, approval, lease_sale, award, application, complaint,
  environmental_review, meeting, decision, notice or announcement, by written rules over the title and the Register's
  action line (a release's opening words too). A Register rule is a rule, or an approval of a state's program or plan.
- **action_status**: proposed, final, effective, stayed, vacated, withdrawn, filed, open, scheduled, issued or announced,
  as of the document's date: a rule is "effective" only when its effective date is on or before the document's own date,
  and a rule whose effective date comes later stays "final", on the page too, after that date has passed (the monitor's
  Status is its newest document's, "as of the newest document"; audit of 26 November 2026, finding 6: on the file of 25
  November, 96 of the 126 records marked final had an effective date on or before 26 November).
- **dates** and **dates_evidence**: every dated step the text states, as kind and date (effective, expires,
  comments_due, intervention_due, review_due, decision_due, meeting), each with the sentence it stands in or the record's
  field. A date counts only where a deadline's or an effective date's words stand right before it; the date of a
  filing, a signature or a past docket is not a step.
- **next_step**, **next_step_date**, **next_step_evidence**: the first of those steps on or after the document's date.
- **figure_value**, **figure_unit**, **figure_evidence**: the action's own figure, from the title or the document's
  opening paragraph only (a summary and the opening of its supplementary information; a notice's first paragraphs), in
  MW, GW, kW, MWh, kV, Dth/d, Bcf/d, MMcf/d or USD; a size before a voltage, a voltage before a sum of money.
- **docket_ids**: the docket and project numbers, one form each ("050-616" and "50-616" are both "50-616").
- **fields_from**: what the fields were read from (record and text, text, record and summary, summary, record, title).

Tested on 30 stored actions whose answers were written from their own texts (`tests/fixtures/policy/`, 30 of 30 on
each field) and checked on the other 50 of the audit's sample (`docs/reviews/policy-audit-2026-11-06.md`, "Session
3056"). The scorer's policy note gained one sentence the same session: the sector is the part of the energy system the
action applies to, and "policy" only when the summary and the title name none.

## 15. The impact read: one sentence, and the table it bears on (session 3058, chain 166)

`warehouse/policy/impact.py` writes an action's impact read as one sentence in two parts, kept apart so that a model
never chooses where an action shows:

- **What changes** (the model's clause): from the action's own text only, who must, may or may no longer do what, and
  from or by which date, in at most 40 words. The clause is kept only when the words of the text it rests on (its
  quotation) stand in the text word for word, every number in it stands in the text, it is one sentence (a stop in
  "p.m.", "Inc." or an initial is not a sentence's end), it holds no em or en dash and no word of opinion (an adjective
  of size or importance, a verb that asserts nothing, a word that judges). Terms of art are not opinions: "no
  significant impact", "significant adverse comments", a "major license". A clause that fails is dropped and the
  reason kept.
- **Where it bears** (written rules, `TABLE_RULES`, every table one that `coverage.csv` holds; the first rule that
  holds names it): the Renewable Fuel Standard to `epa_rfs_rins_monthly`; the NRC's biweekly notices and license
  transfers to `nrc_license_actions`; non-light-water and advanced reactors to `nrc_advanced_reactor_preapplicants`;
  construction permits, early site permits, design certifications, combined licenses, limited work authorizations and
  SMRs to `nrc_new_reactor_applications`; any other NRC action to `nrc_license_actions`; a DOE LNG docket to
  `doe_lng_export_applications`; a FERC hydro project's preliminary permit to `ornl_hydropower_pipeline`, its
  relicensing to `ornl_hydropower_relicensing`, anything else of it to `ornl_eha_hydropower_plants`; gas storage to
  `eia_gas_storage_capacity_monthly`; a FERC LNG terminal (its title) to `eia_lng_liquefaction_projects`; a FERC CP or
  PF docket, or a gas pipeline, to `eia_gas_pipeline_projects`; ISO New England's interconnection to
  `isone_interconnection_queue`, any other interconnection queue or agreement to `interconnection_queue_summary`;
  reconductoring, dynamic line rating and transmission lines or projects to `grid_network_links`; large loads and
  datacenters to `large_load_rules`; DOE's emergency orders keeping plants online to `eia860m_retired_generators`;
  EPA's rules for power plants (generating units, steam electric, coal ash) to `epa_needs_units`; OSMRE and coal
  mining to `eia_coal_mine_production_annual`; BOEM's wind to `boem_renewable_leases`, its oil and gas to
  `boem_ogor_lease_production_monthly`; BLM's oil and gas to `blm_oil_gas_statistics_annual`; capacity markets to
  `iso_all_capacity_prices`; a reliability grant to `eia861_utility_reliability`;
  solar, wind and geothermal to `eia860m_planned_generators`; anything else to `policy_actions` itself. The page is the
  one whose own list of tables in `site/lib/pages.ts` names the table, else the table's row of the data catalogue
  (`/data#<table>`).

The sentence is the clause, then "; it bears on <table> (<page>)", written by code. The map was graded on the 30
actions of `tests/fixtures/policy/actions_3056.json` against tables written from their texts (30 of 30) and read
against 30 more of the audit's sample, where four of its rules were found wrong and fixed. On those 60 actions the
model (Claude Sonnet 5.5, under the owner's key, 63 calls, USD 0.45 in all) wrote 60 clauses; 54 were kept and 6
dropped (a quotation not in the text 3, over 45 words 2, a number not in the text 1). The reads are
`docs/reviews/policy-impact-2026-11-06.csv`, for the owner's reading; no table of the warehouse holds them yet.

## 16. The monitor (sessions 3057 to 3064, chain 166): one record a proceeding, its page, its tracer, its limits

**The record.** `warehouse/policy/records.py` groups the documents of `policy_actions` that name one proceeding into
one record: a FERC docket with its amendments (CP25-539-000 and -001), a hydro project's numbered proceeding
(15249-002), an NRC docket ID (NRC-2026-0265), an EPA, DOE, BOEM, OSM or IRS docket, a RIN, a DOE LNG docket, an
OSMRE program amendment (WV-124-FOR). Ids are joined across documents. A bureau's billing code (BLM's
A2407-014-004-065516 stood on 52 rows of unrelated matters), an NRC plant's license docket (50-261, which spans
exemptions, a renewal and a transfer) and a document number make no record. A document that names no proceeding joins
only a repeat of its own title from its own body within 45 days. The record keeps every source of every document (the
Register's pages, the releases folded into them, the linked news stories) and a history in which a repeated notice is
one step with every date (the NRC's four weekly notices of one application). Its status is its newest document's; its
next step the first dated step of any document on or after that document's date; its significance the highest. A withdrawn record has no next step and no line in the month ahead on the page (chain
1010): the dated steps the file holds for it are those of the document it withdrew, as with the NRC's withdrawal of
the AP1000 design certification renewal on 4 December 2026. For four DOE direct final rules whose effective date
later notices delayed, the page prints no date and no line in the month ahead until those notices are read again: the
dates held for them are the Federal Register's record dates of the notices. On
the archive's copy of 6 November: 2,020 documents, 1,495 records, 301 of them with more than one document.

**The file and the page.** `warehouse/policy/monitor_site.py` writes `site/data/policy/monitor.json` (a daily soft
step, `policy_monitor_records`, after `policy_monitor_site`; never a file with fewer records than the one held), one
row a record, with its body, instrument, status, sector, grids (those the reads of `policy_reads` name and those a
title names by `rules_in_motion.OPERATOR_WORDS`), states, next step, every dated step with its words and document,
figure, impact sentence (`warehouse/policy/impact_reads.csv`, section 15), plain read, the table it bears on, sources
and history. The monitor is a view of `/policy` (`?view=monitor`, in review with the page): filters at the left (body,
instrument, status, sector, grid, state, date range, significance, each choice with its count) and the results at
the right; a sort on every column (an empty value last either way); "N shown of M records held"; a row opens to its
proceeding, history and sources; the evidence of each date and figure and the quotation of each impact sentence as
hovers. Above the table, the calendar: the actions of the past week (from seven days before the day to the day, both
counted: eight calendar days; audit of 26 November 2026, finding 4) and every dated step of the thirty days
ahead (comment and intervention deadlines, effective dates and ends, hearings and sessions, environmental documents
and decisions due), of the records the filters leave. Below it, the charts of every record of the file: records by
month and body, records by sector and band of significance, and the figures stated by month. Since session 1876
(policy faults row 28) that table adds nothing: for each month of a record's newest document and each unit, it counts the
records stating a figure in that unit and shows the largest, with its record (a sum had added a terminal's cost
estimate to a penalty). Sessions 3062 to 1876 drew the MW and USD summed by month; this paragraph said so until the
audit of 26 November 2026 (finding 7). The filtered records download as CSV with every source, with a Python and a
Stata reader of that CSV.

**The tracer.** Each date and figure the page shows carries a key (`policycal|<record>|<document>|<kind>|<date>`,
`policyfig|<record>|<document>|<value>|<unit>`, as `data-check`; the `policysum|<unit>|<month>|<value>|<records>` key of
session 3062 is no longer drawn, and the check of a sum stays for an older file's keys), which
`site/scripts/policy-figures.mjs` prints as the page makes them and `scripts/check_policy.py` traces: a step to its
document's row of `policy_actions` (the connector's own columns, or what `fields.derive` reads from the row's summary
where the copy holds no text), a figure the same way, a sum to its records' figures, each traced, added. ok, FAIL, or
"not here"; exit 1 on a FAIL. On this laptop's copy of 6 November: 287 keys, 287 ok.

**The limits: what the monitor cannot see without a document feed, and the feeds that would close it** (named for the
owner, not pulled):

| What is missed | Why | The feed that would close it |
|---|---|---|
| FERC's own orders, filings and eLibrary documents not printed in the Register (most orders on rates, tariffs and complaints) | FERC's pages answer a Cloudflare challenge (session 24) | FERC eLibrary's RSS or its daily "Issuances" list, if its terms allow an automated reader |
| An action's text beyond its Register summary on the GitHub runner | the runner holds no store of printed texts; the data machine's store has them | none needed: the data machine's daily run derives the fields from its store |
| State commissions beyond the ten read for large loads, and every state's orders outside that topic | the refresh reads ten open-docket lists for one topic (section 7) | each commission's docket search or order list, one by one, under its own terms |
| Congress: bills and their votes | not a source of this table | the Congress.gov API (api.congress.gov, a free key) |
| Treasury's and the IRS's guidance not printed in the Register (notices, revenue procedures in the Internal Revenue Bulletin) | only Register documents are listed | the Internal Revenue Bulletin's index on irs.gov |
| ISO and RTO board and committee decisions, and their tariff filings | the grid operators' sites are not read; MISO is paused (its terms) | each operator's own filings page, under its terms; for MISO, only after the owner lifts its pause |
| Court rulings that stay or vacate an action | no court source | CourtListener's API (Free Law Project), with its terms |
| BOEM lease sales' results (the bids) | the Register prints the notices of sale, not the results | BOEM's lease sale statistics pages |
| Virginia's commission | paused: its robots file disallows every automated request | none while the pause stands |

**The replication (session 7006).** `replication/policy/replicate.py` groups the documents of `policy_actions` into
records by this section's words alone (and the same-day RIN split of session 7002), and recomputes each record of
`monitor.json`: its documents, count, dates, body, title, instrument, status, significance and the sector of the
document that has it, every step, the next step, the figure, the sources, and the documents of the plain read and the
significance. On 16 November 2026 it found one fault (row 32 of the review): 27 DOE releases kept from earlier runs
carry no fields in the table, and the file derived them as it was built; `policy_sources.fill_bare` now reads them from
their own rows before the write. `replicate.do` rebuilds five document counts in Stata, its expected values at its top.
Since session 7002 the file also carries `plain_doc` (the document a plain read is of) and `significance_doc` (the
document that scored the highest significance, with the scorer's why), and 1,033 of 1,523 records hold dated steps,
the fields of 1,792 documents read from their printed texts.

**The rule changes (session 7009).** FERC's orders in the grid operators' large-load dockets, and the commissions' and
operators' steps beside them, are not printed in the Federal Register. The research pass of 13 November holds 15 of them
(`utility_large_load_rule_changes`, group `operators_federal`), each with its document; `monitor_site.py` reads them as
documents of the monitor by written rules: the body by the docket (a FERC docket, ER or EL, is FERC's unless the step
is a board's approval, which is its operator's; an ERCOT revision request, NPRR or PGRR, is ERCOT's even beside a PUC
project number; a Texas PUC project number the PUCT's; a Pennsylvania PUC docket, M- or C-, the PA PUC's; else the
party's), the instrument and status by the kind of change (order issued: an order, issued; filed: an application,
filed; approved: an approval, issued; amended: an order, issued; in effect: an order, effective; suspended: an order,
stayed; hearing set: a meeting, scheduled; other: a notice, issued), the title the rule's name, no significance and no
sector (not scored). On 16 November they joined 12 records, five of them records of FERC dockets the monitor held
(EL26-71, EL26-67, ER26-3591); the file holds 2,078 documents and 1,533 records, and the replication reads 23,269 of
23,269 equal.

## 17. What chains 169 and 178 changed in the fields, and how well they hold (sessions 3122 to 3145)

Section 14 describes the fields as session 3056 wrote them. Since then:

- **The dates** (sessions 3125, 3141). Kinds added: `filing_due` (a filing the action asks of someone: "Final amendments to the application must be filed ... on or before", a reporting deadline extended "from March 31, 2026, to October 30, 2026") and `review_petition_due` (a court petition's deadline: "petitions for judicial review ... must be filed in the D.C. Circuit by"). Read as well: a water quality certification's deadline ("Reasonable Period of Time to Act ...: One year, August 27, 2027", a `decision_due`); abbreviated months and weekdays ("Tue., Oct. 13, 2026"); an event's date under its own heading ("Evening Scoping Session" / "Date: Tuesday, ..."); a list of meetings; "answers" and "commenting" as comment words; a schedule's "--" before its dates; an hour without minutes or "p.m." and a city's time; a meeting someone "will hold". A date being replaced ("June 4, 2026'' to read") is left out.
- **The figure** (sessions 3126, 3142). Where the title and the opening paragraph state none, a figure of the text's first 9,000 characters, only after the words of a stated total ("total installed capacity", "total planned funding", "project will receive up to"); a notice without a summary is read over 4,000 characters, not 1,800; inside any read, a figure after a stated total's words comes before the units listed ahead of it. "$1.2 million," keeps its scale (it lost it until session 3126: 13 records of the archive's copy read a million times too small, never landed).
- **The instrument** (session 3140). An order on a petition; a scoping period before its sessions; a hearing's notice, a technical conference, an open house and meetings in the plural; an environmental review's schedule; a general permit proposed or issued as an approval; an award only with its words in the title or beside a sum of money; the NRC's "order imposing procedures" stays an application's notice.
- **The status** (session 3060). "Withdrawn", "vacated" and "stayed" only where the action itself is (not a reinstatement of a terminated lease, a land order's withdrawal of land, a motion to vacate, "Stay Informed").
- **`scope`** (sessions 3129, 3142), a new column: "out of scope: <why>" by a written list (an agency's personnel board, a laboratory's security boundary, electronic reporting rules, a fellowship or scholarship, an inventory under the Native American Graves Protection and Repatriation Act); marked, never dropped.
- **The place** (sessions 3127, 3131, in `warehouse/connectors/policy_sources.py`). A public body named with its postal code ("City of Pelican, AK"); Alaska's census areas; a plant or site "located at" a place; a part of a state ("in southwestern Colorado"), a venue's address passed over for the next sentence; a water within one state (Cook Inlet, the Beaufort and Chukchi Seas, Norton Sound, Puget Sound). Session 157's test of 87 documents stays at 85.

**How well they hold.** On the 80 actions the rules were written against (`docs/reviews/policy-audit-2026-11-06.md`), 206 faults before and 21 held after, 18 of them the held scores waiting for a rescoring and 3 left by design. On 80 others never used to write a rule (`docs/reviews/policy-audit-2026-11-06-fresh.md`, session 3139): before that sample's own fixes, the instrument held for 71 of 80, the dates for 47 of 60 rows that state a step, the figure for 10 of 12, the scope for 79 of 80, the places and bodies with no fault found; after sessions 3140 to 3142, every class on all 80. The first numbers of the fresh sample are the honest measure of rules written elsewhere; a third sample would measure the rules of sessions 3140 to 3142 the same way.

**The scorer's policy note** (sessions 3056, 3130, 3131) has three sentences of this work: the sector is the part of the energy system the action applies to; a procedural notice is 1 to 3, an EA, a scoping notice or an accepted application 4 to 6 unless it decides the project; coal ash and wastewater are generation, mining other. They apply to actions scored after the landing. Three trials in memory on the first sample (no score written) put class 4's and class 10's rows right and showed the cost: at 5 or more, 20 of 80 against 28 held, so a rescoring of the held actions would show about 29% fewer on the page's default view. Whether to rescore is the owner's ruling.

**The third sample** (sessions 3151 to 3154, chain 186; `docs/reviews/policy-audit-2026-11-06-third.md`): 80 more actions never used to write a rule (rows 801 to 1200 of the newest), read with the rules as chain 178 left them. Before that sample's own fixes: the dates held for 43 of 52 rows that state a step (83%; 86% on the fresh sample), the instrument for 74 of 80 (93%; 89%), the status for 78 of 80, the figure for 13 of 15 rows with an own figure (two per-acre rates taken wrongly), the scope for 78 of 80; the places and bodies with no fault found. Each sample brought wordings the last did not hold (hearings EPA "will hold", compliance and payment dates, releases that announce a decision or a meeting, rates and ranges), and each was fixed with its own words as a test: the rules now read `filing_due` from compliance filings, a payment's "due date" and an extended deadline; an agency's own deadline for its final rule as `decision_due`; objections and hearing requests as interventions; a release's title for the meeting or decision it announces; no figure from a rate, a range or a change; and a pesticide's tolerance or an official sworn in as out of scope. Two guards keep a filing deadline from restating a comment deadline and keep a date a party asks for, expects or plans out of the steps. The honest rate of a fresh sample has stayed near 85% to 93% by class; a fourth sample would measure these fixes the same way.


## 18. The states' laws on large loads, under the monitor's records (chain 302, sessions 7201 and 7204, 16 November 2026)

- **What it is.** Under the records of `/policy?view=monitor`, the rows of `state_large_load_laws` (`docs/methods/large_load_research.md`): 27 laws and bills of the 2025 and 2026 sessions and 1 held, one row each, with the status and its date (the text's cite on hover), the effective date, the smallest load the text names, and what it requires topic by topic, each topic's words and cite on hover. A topic a law names twice is numbered. They are not records of the monitor and take no part in its filters' counts, its calendar or its charts.
- **It follows the State filter.** The address `/policy?view=monitor&state=TX#large-load-laws` opens on a state's laws; the All grids tab links a rule's state so.
- **A state with no row is never said to have no law.** The research's legislation files record, by state, what was searched where nothing was found, the legislatures whose sites could not be read, and one bill that was read and is withheld (Texas S.B. 6: its copy sits on a path the legislature's robots file disallows). The block says "none found where searched", "not read", "S.B. 6, read and not shown" (a row of its own, its cells blank) or "not searched", with what was searched on hover. Where the research's words hold a lead from the news, which is not verified, they are not carried and the hover names the research file. The builder (`warehouse/derived/large_load_rules_page.py`, `law_searches`) writes them; 22 states have such a record, and Alaska and Hawaii none.
- **A chosen state links its utilities' own rules** on the All grids tab (`/cost-of-power?view=allgrids&rstate=<ST>#large-load-rules`), with their count and the count of changes in the 90 days to 13 November 2026 and those read since, to 26 November 2026 (every change of `utility_large_load_rule_changes`; the words are read from the table's Window line since session 11416, the changed-since audit's finding 21; not the 90 days to the page's day: audit of 26 November 2026, finding 5); there the State filter chooses the changes too.
- **A held law** (Indiana's, read on a site whose terms ask permission) is its state and bill and four blank cells that say "license needed".
- **The rows drawn are the rows counted** (session 7600, the browser read of 16 November 2026). The bill read and not shown is a row of the block and not of the table, so the line reads "28 of 28 shown, and 1 read and not shown" with every state, and "0 of 28 shown, and 1 read and not shown" for Texas alone. A law whose text prints no status date says "date not published" under its status.
- **The State filter's hover says what a record is:** a federal action or a release of one of four bodies. A state commission's own dockets are not records, and a grid operator's action that names no state is under Grid.
- **Counts:** `largeload|laws|public`, `|held`, `|status|<status>`, each drawn with its key and counted again from the same file by `scripts/check-values.mjs`.
- **Read as a regulator's staffer for ten states:** `docs/reviews/policy-read-2026-11-16.md` (11 rows: 5 fixed on the site, 4 asked of the data machine, 2 for a ruling).
- **Tests:** `site/scripts/test-large-load-rules.mjs`, `site/scripts/test-large-load-render.mjs` (the block drawn to HTML for no state, Maryland, Virginia, Texas, and Georgia with Arizona and Hawaii), `tests/test_session7204_policy_read.py`.

## License (chain 229, 13 November 2026)

The Public Utility Commission of Texas's link policy, read by chain 229's session 4102 (read 1689 of `warehouse/metadata/license_reads.csv`, https://www.puc.texas.gov/agency/about/policies/linkpolicy/), gives the verdict "needs written permission": "Site owners should contact the PUCT to request permission to use or copy content from the PUCT's website." `policy_actions`, `policy_action_tags` and `policy_reads` hold the PUCT's news releases, so by the owner's ruling of 12 October 2026 they are held "license needed" (`warehouse/metadata/license_status.csv`; their flags stay public) and are out of Redivis version 1. Whether to drop the PUCT's rows from the tables or to ask the PUCT is the owner's ruling (default: held).

**The monitor (session 11405, the weekend page of 28 November 2026, decision 1).** The monitor view draws `site/data/policy/monitor.json` with no license gate, so `monitor_site.py` leaves out every record one of whose sources is on the PUCT's pages or the Texas Governor's (`puc.texas.gov`, `gov.texas.gov`; `HELD_HOSTS`): on the file of 27 November 2026, 38 of 1,584 records (the PUCT 21, the Texas Governor 17), 11 of the 295 the view shows as it opens. The tables keep them, held.
