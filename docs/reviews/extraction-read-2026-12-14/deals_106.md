# The 106 deals of the audit of 6 November 2026, read again on 14 December 2026

Energy Research Warehouse (ERW), chain 910, session 23001. One reader, no model call, no web request. Every count below is printed by a script from a file; the grades are in `deals_106.csv`, the counts in `deals_106_tally.txt`.

## Method

1. The 106 `event_id`s of `docs/reviews/deals-audit-2026-11-06/sample_deals.csv` (D001 to D106) were looked up in today's `energy_deals` (590 rows, restored today from the warehouse of record; its last extraction is 2026-11-13T15:10:15Z). All 106 are present: none folded, none removed.
2. Each row was read against its stories' stored title and summary only, with the rubric of the audit's README: not a deal; party; kind; MW, MWh, USD, price, term; status; AI-power tag; place; confidence.
3. Today's stored values were graded. Kind was graded on today's `kind` column (session 2232) against the vocabulary of `warehouse/deals/fields.py`; status counts as stored where `status` or `stage` holds it.
4. The audit's own calls were kept where it named them (a fund close or an IPO is a deal; a sum in euros is right as empty; the lender and borrower roles are not counted). Where this reader grades the same stored value differently, the note ends "[reader's call on the same stored value: ...]" and the table gives the count with those calls put back.
5. The stored values of 6 November are not on this machine (the table is not in git), so "what changed" is read from the row itself: all 106 rows are `fields_version` upgraded and were extracted on or before 2026-11-05T23:43:21Z, the run the audit read.

## The fault classes, then and now (of 106)

| Class | 6 November | Today | Today, the 6 November reader's calls kept |
|---|---|---|---|
| Place missed | 17 | 16 | 16 |
| Status missed | 14 | 15 | 14 |
| Not a deal | 12 | 13 | 12 |
| Kind wrong, or no word for it | 11 | 9 | 8 |
| A party a description | 7 | 6 | 7 |
| AI-power tag wrong | 6 | 6 | 6 |
| A party wrong | 4 | 6 | 4 |
| MW missed | 3 | 3 | 3 |
| Confidence too low | 3 | 3 | 3 |
| USD missed | 2 | 2 | 2 |
| USD wrong (another sum) | 2 | 5 | 2 |
| Price wrong | 1 | 1 | 1 |
| Term missed | 1 | 1 | 1 |
| Status unsupported | 1 | 1 | 1 |
| A party missed | 1 | 1 | 1 |
| Confidence too high | 1 | 1 | 1 |
| MW wrong, MWh, price missed, place wrong | 0 | 0 | 0 |
| Fault marks in all | 86 | 89 | 82 |
| Rows clean on every field | 45 | 43 | 48 |

Rows with a fault of any class: 61 then, 63 today. Clean both times: 39. Clean then and not today: D001, D013, D038, D039, D045, D053. Not clean then and clean today: D002, D020, D044, D097.

## Why so little moved

- The whole table today: 590 rows, 529 `fields_version` upgraded and 61 of version 2232 (the 61 extracted on or after 6 November). The audit's sample is 106 of the 529.
- The mends of sessions 2257 to 2288 (place, kind, stage, parties, the AI rule, another thing's sum, a project led, talks with one party) are checks a new extraction passes (`warehouse/deals/extract.py`, the block from `fields.sum_of_other` to `fields.one_party_talks`). Each counted its fall on a fresh extraction of stories, recorded and replayed (`tests/fixtures/deals/`), not on the stored rows. None rewrote a stored row.
- What did reach the stored rows: the `kind` column (`fields.upgrade`, from the row's own asset, technology and type, without its evidence or stories), the cross-check flags (3 of the 106: D019, D066, D071; `crosscheck.py` flags and does not correct), and `status_history` (3 of the 106). A stage is on 2 of the 106 (D004, D027).
- The 61 rows extracted under the mended rules were not read here: this read says nothing about them.

## The ten worst rows today

Two rows carry three marks and 22 carry two (the list is in the tally). The eight two-mark rows below are this reader's choice of the ones whose stored values mislead most.

| n | Marks | What is wrong |
|---|---|---|
| D001 | 3 | A credit backstop stored as kind other; usd 19bn is the lease's ("contracted to Anthropic under $19bn deal"); "to serve" with no status |
| D103 | 3 | DNO, the rival bidder ("outbidding Norway's DNO"), in other_parties; the offer has no status; "Egypt entry" with no country |
| D045 | 2 | kind gas_buildout rests on technology gas, a word no held story has; usd 7bn is the plant's ("Over $7 Billion Texas Power Plant") |
| D069 | 2 | usd 15bn is the "AI infrastructure" investment, stored on the nuclear purchase; no status |
| D094 | 2 | A seeking ("seeks 80% equity selldown") kept as a deal; 80 with unit % still stored as a price |
| D077 | 2 | A permission ("Putin Allows TotalEnergies to Sell 10% Stake") kept as a deal, status announced |
| D054 | 2 | The raiser is stored as "Fusion Startup"; confidence 0.75 |
| D092 | 2 | Vital, another deal ("Ahead of Closing Vital Deal"), in other_parties; "Sells" with no status |
| D037 | 2 | ai_power True on "as AI demand booms", no AI party; "US power company" with no country |
| D021 | 2 | kind ppa on generation equipment "locked in" on the way "Toward Hyperscaler PPA"; no status |

## The classes that fell, and the mend behind each

- **Kind wrong: 11 to 9 (8 with the calls kept).** Seven rows left the class. Six by the `kind` column: D044, D059, D070, D097 now compute_capacity beside `deal_type` offtake, and D100 capital beside joint_venture (session 2232, commit `67c7e7d0e`, `fields.upgrade` and `fields.kind_of`); D020 m_and_a beside other (session 2258, commit `f5030b25a`, `fields.other_of`: "the deal's words: stake"). The seventh, D085, left only because this reader grades it not a deal; its kind is still capital for a stake sale. Five rows entered: D024, D045, D080 on the new column (capital for a loan "to finance uprates", gas_buildout on an unstated fuel, capital where "May Restart Abandoned US Nuclear Project"), and D001, D013 where the column holds the same word other for credit support, which `fields.other_of` itself calls project finance when it is given the evidence.
- **Place missed: 17 to 16.** D002: country Bahamas is stored today. Cause not traced: the row's `extracted_at` is the run the audit read, and no log of that run is on this machine, so either the value came later or the first read missed it.
- **A party a description: 7 to 6.** D100 only, and only by this reader's call ("US government takes 5% stakes": the government is the buyer). No stored value changed.

## The classes that did not fall

Every other class holds the same rows as on 6 November. Where today's count is higher, the added rows are this reader's calls on unchanged values, not new faults in the table:

- Not a deal 12 to 13: the same 12, and D085 ("looks to raise $2.1 billion stake sale", a seeking as D048 and D094 are).
- Status missed 14 to 15: the same 14, and D001.
- A party wrong 4 to 6: the same 4, and D038 ("Blackstone-Backed") and D039 ("Infratil Shares Surge as CDC Signs"), a backer and a shareholder in other_parties, the fault the audit counted on D070 ("Nvidia-backed"). Of the six, one wrong party is a counterparty of its deal in `deal_counterparties` (Meta, D046): the directory reads buyer and seller, not other_parties (`runs/c910/deals_reread_backers.py`).
- USD wrong 2 to 5: the same 2, and D001, D045, D053, sums the audit's notes already named as another thing's and graded ok; session 2271's `fields.sum_of_other` now refuses the last two at extraction.
- AI-power tag wrong 6, MW missed 3, USD missed 2, price wrong 1, term missed 1, status unsupported 1, a party missed 1, confidence too low 3 and too high 1: the same rows, the same stored values. D019 and D066 carry a cross-check flag naming the missing figure; the figure is still empty.

## What a code mend could still remove

A dry run (`runs/c910/deals_reread_refinish.py`, nothing written) gave each of the 106 stored rows to the rules today's code already holds, with the row's evidence sentences and its stories' words, no model:

| Class | Faults today | Removed by the rule's answer | Rule (`warehouse/deals/`) |
|---|---|---|---|
| Kind wrong | 9 | 6 (D001, D013, D021, D024, D030, D080) | `fields.kind_of` with the evidence and the stories |
| Status missed | 15 | 10 | `fields.stage_from_words` |
| Place missed | 16 | 4 (all the United States) | `fields.country_of` |
| AI-power tag wrong | 6 | 6 | `fields.ai_of` |
| USD wrong | 5 | 2 (D045, D053) | `fields.sum_of_other` |
| USD missed | 2 | 1 (D031) | `fields.usd_stated` |
| Not a deal | 13 | 2 (D055, D065) | `fields.project_led`, `fields.one_party_talks` |
| A party a description | 6 | 1 (D082) | `deal_parties.unnamed`, `deal_parties.fault` |
| In all | 89 marks | 32 | |

The same pass would change 4 values this reader graded ok: D033 (country United States from "US LNG", which describes the developer), D005 (AI tag to false: "tied to data centre buildout"), D105 (AI tag to true from "data centres" in the buyer's description), D082 (dropped as two governments). So kind and stage are safe on this sample (no other value changed); the AI rule, the country rule and the rules that drop a row need a read of their changes first, and dropping a row is a ruling.

The gap in the code: `fields.upgrade(row)` reads the row alone and runs once (it returns a row that already has a `fields_version`), and `extract.upgrade_file` passes it nothing else. No function gives a stored row the checks a new extraction passes.

What no rule in the code removes: the other 11 rows that are not deals (plans, pledges, seekings, a permission, two governments as other_parties: the mended prompt refuses them, so the mend is `extract.py --reextract`, a model run on the data machine at the owner's spend); 12 places the country rule does not read (ten outside the United States or a second state, and "US IPO" and "US government", where no asset word follows); MW missed 3; term missed 1; price wrong 1 (`fields.energy_price` exists, the stored 80 "%" was never passed through it); the five wrong names in other_parties, which no check reads (`deal_parties.unnamed` reads buyer and seller); two of the five are of the form "X-backed" (D038, D070).

## A ready patch (not applied)

A function only, with no caller: it changes no table until a session on the data machine calls it under the lock, prints its notes, and has them read. On the 106 rows (`runs/c910/deals_reread_patchcheck.py`): 13 rows changed, 6 kind faults and 10 status-missed faults removed, no other value changed, a second pass changes nothing. Its effect on the other 423 upgraded rows has not been read.

```diff
--- a/warehouse/deals/fields.py
+++ b/warehouse/deals/fields.py
@@ -501,2 +501,26 @@ def upgrade(row):
                fields_version="upgraded")
     return out
+
+
+def reread(row, evidence, text):
+    """A stored row marked "upgraded" read again with what upgrade() did not have: its evidence sentences (the
+    internal table energy_deals_evidence) and its stories' words. No model. Two fields only: kind, by kind_of as a
+    new extraction passes it, and stage, from the deal's own words, only where status and stage are both empty.
+    Returns (row, notes); the caller writes the stage's span to the evidence table and the status from the stage,
+    as session 2259 does for a new extraction. A row of another fields_version is returned as it is."""
+    out, notes = dict(row), []
+    if (out.get("fields_version") or "") != "upgraded":
+        return out, notes
+    parties = [p for p in str(out.get("other_parties") or "").split(";") if p.strip()]
+    k, kb = kind_of({**out, "kind": "", "other_parties": parties, "evidence": " ".join(evidence)}, text)
+    if k != (out.get("kind") or ""):
+        notes.append(f"kind {out.get('kind')!r} to {k!r}: {kb}")
+        out.update(kind=k, kind_basis=kb)
+    if not (out.get("status") or "").strip() and not (out.get("stage") or "").strip():
+        for ev in evidence:
+            s, span = stage_from_words(ev)
+            if s:
+                notes.append(f"stage {s!r} from the words {span!r}")
+                out["stage"] = s
+                break
+    return out, notes
```

## Limits

- One reader. The 6 November read had three readers and a session's check of six calls; 8 rows here differ from it by a call on the same stored value (D001, D013, D038, D039, D045, D053, D085, D100), each marked in its note.
- D004: mw 22 and one evidence sentence rest on a second story (news:3d73f32a4f354281) that is not in `news_stories`; the figure could not be checked and is graded ok.
- Whether a stored value changed since 6 November is inferred (the row's `fields_version`, `extracted_at`, flags and history), not compared with a copy of that day's table.
- `changed_since` in the CSV compares the grades, field by field; the reader's kind word is not compared (the vocabulary changed), `kind_ok` is.

## Files

- `docs/reviews/extraction-read-2026-12-14/deals_106.csv`: the 106 rows, today's grade, `changed_since`, a note quoting the story's words.
- `docs/reviews/extraction-read-2026-12-14/deals_106_tally.txt`: the counts above, with the rows that stay, went and are new in each class.
- `runs/c910/` (not in git): `deals_reread_draw.py` (the draw, to `deals_reread.json` and `.txt`), `deals_reread_grades.csv` (the grades as read), `deals_reread_build.py` (the CSV and its checks), `deals_reread_tally.py`, `deals_reread_refinish.py` and its `.out` (the dry run), `deals_reread_patchcheck.py`, `deals_reread_backers.py`.
