# Part A notes: hosts, refusals, what was skipped (chain 996, 24 December 2026)

**Not meant, reported first.** (1) `read_page.py` does not apply a crawl delay that stands before the first user-agent line: obvious.com's file opens with a delay of 10 seconds, and my first two requests there (home page, terms) may have been closer than that (not measured); the third waited. (2) On primary.vc the host's first page was the thesis itself; its terms, read second, bar automated readers. Its text was never printed, read or used. (3) The reader kept its page records in its own store, `runs/c975/pages/`, not under `runs/c996/form/`.

Every page was read with `warehouse/thesis/read_page.py` only, each host's terms before its second page. WebSearch: 4 searches of about 15, none refused.

| Host | Robots file | Terms page | What the terms say of automated access | Outcome |
|---|---|---|---|---|
| obvious.com | all agents allowed; crawl delay 10 s | /legal/termsofuse/ | nothing; use for personal information only, no copying | read: 1 thesis |
| www.usv.com | allowed but three folders | none linked | none found | read: 2 theses |
| salesforceventures.com | allowed but two folders | www.salesforce.com/company/legal/sfdc-website-terms-of-service | nothing; content not to be used without permission unless the law permits | read: 1 thesis |
| www.salesforce.com | long file, no Anthropic agent named | (the page above) | as above | terms only |
| www.dcvc.com | allowed but four paths | /terms-of-use | nothing | read: landing page and 1 chapter |
| www.extantia.com | sitemap line only | /imprint | nothing; German copyright note, copies for private use only | read: 1 thesis; one address answered 404 |
| b.capital | allowed but two API paths | /terms/ | nothing (the page is mostly a privacy policy) | read: 1 thesis |
| www.mvp.vc | empty | /legal/terms-conditions | nothing (investment disclaimers) | read: 1 thesis page |
| tdk-ventures.com | allowed but admin and query addresses | /terms-of-use/ | nothing; personal information only | read: one card, not a thesis |
| www.primary.vc | sitemap line only | /terms | BARS any robot, spider or automatic means | stopped; nothing used |
| www.bvp.com | allowed but two folders | /legal | BARS spidering, scraping and other automatic access | stopped after home and legal pages |
| collabfund.com | empty | /terms-of-use | BARS access by automated methods, scraping and bots | stopped after home and terms pages |
| www.energyimpactpartners.com | shuts ClaudeBot, anthropic-ai and Claude-Web out by name; ai-train=no | not asked | not read | refused by the reader; nothing asked |
| lowercarbon.com | all allowed | none linked (privacy only) | not read | home page only; no thesis linked from it |

**Refused or barred (final, no way round sought):** Energy Impact Partners (robots), Primary, Bessemer, Collaborative Fund (terms). Bessemer's roadmaps and Primary's grid piece would have suited the set; they need the firms' permission.

**Skipped and why:** TDK Ventures' page on data-centre power is a card (a status label saying whether the firm is still open to the area, a paragraph of scope, the team), not an argument; noted for its status label. MVP's report continues in a download (its four fields, a priority table, companies to follow, risks): not read, so its risk part is known only from its own summary. DCVC's report has over thirty parts; I read the contents page and one energy chapter. No PDF, form or archive was opened.

**Limits of the reading.** The reader gives text, so charts were seen as captions only; "no chart" on the page means no caption in the text. Word counts are from the saved text, less menus. Terms that limit use to personal information (Obvious, TDK) or ask permission for use of content (Salesforce, Extantia) do not bar reading; nothing was copied; whether describing form is within them is **for Samuel's ruling**.

Scratch: `runs/c996/form/` (`rp.sh`, `robots_show.py`, `check.py`, `scratch_notes.md`). No commit, no push.
