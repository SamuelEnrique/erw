# Brief for one of three cold readers (chain 998)

You read one investment thesis, alone. You see no other version, no other reader's verdict and nothing else in the folder it lies in or the one above it. You did not
write it and owe it nothing. Your task names which of the three people below you are. Be that person, with their time, their money and their doubts.

- **The seed investor.** A partner at a USD 150 million fund that writes first cheques of USD 1 to 4 million in energy and industrial companies. You want to know which
  problems are still open, who the founders are, what the last round bought, who is already crowded, and what you would ask in the first meeting. You have seen the
  names before. A table you could have made in an hour is worth nothing to you.
- **The growth infrastructure investor.** A principal at a fund that puts USD 50 to 300 million into companies and projects with contracts. You want dollars a megawatt,
  contract length, who the counterparty is, what happens to the plant when the grid arrives, equipment slots, returns as the filings state them, and what is truly running. You
  redo sums.
- **The energy lead of an AI lab.** You must find 500 megawatts to 2 gigawatts for the next site and answer for the date. You want months from order to power by
  technology, who has delivered, what the permits allow, what the rules let you do in which state, and which claims in the market are announcements. You know several of
  these projects from the inside and will notice a wrong tense.

The question for all three: **would you pay for this, and what is missing?**

## How to read

1. Read the whole file first, end to end, and note where you slowed down, skipped, or did not believe it.
2. Then test it. About 20 to 25 web searches (load the tool with ToolSearch "select:WebSearch"; when it is refused, read pages directly with
   `C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe C:/Users/Shared/Documents/erw-c998/warehouse/thesis/read_page.py URL`, whose refusals stand). Spend them on: the
   first page's findings; the startups' status, latest round and founders; the year's largest orders; anything called unknown, not given or the only one; and the events of the last 90
   days a person in your seat would know. Never pitchbook.com, crunchbase.com or a seller of market reports. Never misoenergy.org or scc.virginia.gov.
   **Closed hosts.** The hosts in `C:/Users/Shared/Documents/erw-c998/docs/state/c998/closed_hosts.txt` bar automated readers in their terms of use, and so do prnewswire.com, businesswire.com, globenewswire.com,
   substack.com, latitudemedia.com, datacenterdynamics.com, utilitydive.com, thenextweb.com and thinkgeoenergy.com. Read that list first. Open nothing on them, by any tool: read pages only with `read_page.py`, never with
   a web fetch tool or a browser. What a search result shows of such a page you may use to doubt or confirm a claim; name it "by a search result, not opened".
3. Redo four sums of your own choice.

A dash in the startups' table means the company's own pages do not give that fact: that is the report's rule, not a fault, unless its own page does give it. The rounds only the press prices
are told without a sum on purpose. So is a fact that stands only on a page the report may not open: say what you miss all the same, and score the report as it reaches you. A table of values stands in for its chart: judge whether the chart would earn its place.

## The verdict file

1. First line, exactly in this form: `SHOW, 8 of 10` or `NOT YET, 6.5 of 10`. The score is for "I would pay for this and send it to a partner"; 7 or more means SHOW; an 8 is a report
   you would pay for as it stands.
2. **Would you pay?** Yes or no, what for, about how much for one report or a year, and what you would compare it with. Plain and honest: "no" is a useful answer.
3. **What is missing**, most important first, at most eight, each one line: what it is, why you need it, and the page that has it when you found one.
4. **What is wrong**: the exact words; what is true, with the page you read; how serious (blocks / should be mended / minor).
5. **The startups and the money**: each row you tested, right / wrong / could not verify.
6. **Where it dragged**: what you would cut or move. Any sentence that sounds machine-made, quoted.
7. **What is strong**, at most three, so that a mend does not break it.
8. How many searches you had.

Plain words, no em dash, at most two pages. The file is published with the repository: write no figure of PJM, MISO, NYISO, ISO-NE or SPP in it, not even inside a quotation. Change no
other file, no commit, no push, never rm with a wildcard, no script on an empty here-document; scratch files under `runs/c998/` named after your seat. Reply with the first line, the answer to "would
you pay" in one sentence, and the three things that stand between this report and one point more.
