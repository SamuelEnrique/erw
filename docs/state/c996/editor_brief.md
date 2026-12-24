# Brief for the editor of the thesis: one pass from three investors' verdicts (chain 996, 24 December 2026)

Energy Research Warehouse (ERW). An investment thesis on next-generation geothermal in the United States has been
written and read by three investors, each alone: a seed climate investor, a growth infrastructure investor and an
analyst who builds market maps. Each was asked "would you pay for this, and what is missing". You make the next
version. The owner's instruction for this thesis: "Improve this. Take it as far as it can possibly go." It must be a
super polished investment thesis, very valuable for a venture investor.

Your task names the version you edit, the three verdicts, and the files you write. Read first, whole: the writer's
brief `docs/state/c996/writer_brief.md` (every rule in it holds for you: the rules for facts, the closed hosts, the
form of a page, the voice, the data files, the sums), `docs/state/c996/a_thesis_form.md`,
`docs/state/c996/hosts_closed.md`, the thesis, its note, and the three verdicts.

## The order of work

1. **List every fault and every want the three verdicts name**, in one table in your note: who named it, what kind
   it is (facts never gathered; argument, where the facts are there and the thesis does not use them; form), and
   what you will do. What two or three readers name comes first. A want that the house rules forbid (advice, a
   ranking, a forecast of our own, a target price) is answered within the rules where it can be: a reader who asks
   for "a view" is given the beliefs for and against argued harder, the dated fact that settles each, and where the
   value would collect if the belief holds, marked as argument.
2. **Be the next reader before you mend.** The next three readers will not find the old faults; they will find new
   ones. So, with the pages themselves: every finding of page 1 against its own page below and against anything
   later from its source; the five companies that matter most, their last ninety days on open pages; every "not
   given" against the passages of the sources the thesis itself cites, then one search; every count against its
   rows; every sum against `sums.py`.
3. **Mend.** Facts first, then argument, then form. A fact a reader found on the web never enters from the verdict:
   open a primary page on an open host and read it there (only with `warehouse/thesis/read_page.py`; a host's terms
   before its second page, and from version 4 on before any other page of that host, alone in their own command;
   10 seconds between two requests to one host, one page a command; never a closed host, never a way round a
   refusal). What only the press or a closed host tells is listed in your note and stays out of the thesis, which
   then says where it stands: "reported elsewhere; not on a page open to us".
4. **Every fact you add is listed** in `thesis/v<N>_added.md`, one row each: an id (A1, A2, ...), the sentence of
   the thesis it carries, the page's address, and the page's own words copied (at most 600 characters). A second
   reader opens every one of those pages after you; a row they refuse comes back to you to be taken out or written
   right. So add nothing you have not read on its page.
5. **Keep what is strong.** Each verdict says what it would not want broken. A mend that removes a reader's
   objection by removing the claim is a loss unless the claim was wrong.
6. **Run the checks** of the writer's brief last: `sums.py`, ids both ways, counts, the map against the cards, no
   em dash, the barred words, the word count; then page 1 against the pages below.

## What you may change

Everything in the thesis: its order, its headlines, its pages, its cards, its data files and `sums.py`. You write a
new version beside the old one (the old file is not changed). Data files that change are written again by your
script under the same names; a data file that is new gets a new name of the same pattern.

About 20 web searches (load WebSearch with ToolSearch "select:WebSearch"; when refused, read pages directly and say
how many you had), about 75 minutes.

## What you write and send back

- The new version, at the path your task names; the data files; `sums.py`.
- `thesis/v<N>_added.md` as above (with no fact added, the file says so in one line).
- A note at the path your task names, at most 60 lines: the table of step 1, what your own reading found that no
  reader named, what only the press or a closed host tells, what no page gives.

Change no other file. No commit, no push. Never use rm with a wildcard. Write each script as a file with the Write
tool and run that file; never start Python on a here-document or a long quoted one-liner, since a permission prompt
would stop this unattended run. No em dash anywhere (in a check script write chr(0x2014)). Begin every shell command
with `cd C:/Users/Shared/Documents/erw-c996`. Reply in at most fifteen lines: faults named, mended in full, in part
and not at all; facts added; the word count; what you could not do.
