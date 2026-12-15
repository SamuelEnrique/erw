# Datacenter facilities: 60 rows read by hand, 14 December 2026

Energy Research Warehouse (ERW), chain 910, session 23003, on the code machine. A second look at the audit of 6 November 2026 (`docs/reviews/deals-audit-2026-11-06.md`, "The facilities: fault classes"), with the same rubric (`docs/reviews/deals-audit-2026-11-06/README.md`) and one added column, `join`. Read against each story's title and summary only. No model call, no web request, no table changed.

Files: `facilities_60.csv` (the grades, G001 to G060), `facilities_60_tally.txt` (the counts below, printed by `runs/c910/facilities_tally.py`). The draw is `runs/c910/facilities_draw.py`; the grades are typed in `runs/c910/facilities_grades.py`; `runs/` is not in git.

## The sample

- The pool: the 195 rows of today's `datacenter_facilities` (462 rows) whose `kinds` holds `news`, each with a member that is a row of `datacenter_projects` (195 rows). The local tables are the archive's copy as of run `20261113T155514Z`.
- The rule: first every entity_id of the 6 November sample still present, then a fill from rows first seen after 6 November, every k-th by `first_story_at` descending then entity_id (the exact rule is the draw script's docstring).
- What it gave: **all 60 of F001 to F060 are still present, each as its own row** (none folded into an operator's site, none removed). So the fill took 0 rows and today's 60 are the 60 of 6 November: G001 is F001, and so on to G060.
- All 60 are stored as they were extracted on or before 5 November (`fields_version` upgraded on 60 of 60, latest `extracted_at` 2026-11-05). Since then they received only `facility_fields.derive` (power_kind, grid, `mw_basis` unstated).
- 6 pool rows were first seen after 6 November and 32 were extracted after it (`fields_version` 2236, runs of 12 and 13 November). None is in the 60; they are read below, outside the sample.

## The fault table (60 shared rows, 0 new)

"Then" is the first read of 6 November (`sample_facilities.csv`). The second read of that day graded replays, not the stored rows.

| Class | 6 November | 14 December |
|---|---|---|
| Not a facility | 5 | 4 |
| Operator missed | 3 | 3 |
| Operator wrong | 2 | 2 |
| Site missed or wrong | 1 | 1 |
| State missed or wrong | 5 | 4 |
| MW missed or wrong | 0 | 0 |
| MW basis unstated (IT or total) | 14 | 14 |
| Status missed | 9 | 10 |
| Status wrong | 3 | 3 |
| Power source missed or wrong | 2 | 1 |
| Utility missed or wrong | 0 | 0 |
| Timeline missed | 2 | 1 |
| Timeline wrong (a year of another event) | 0 in the CSV (1 by hand, class 13) | 1 |
| Confidence too high | 0 | 0 |
| Confidence too low | 6 | 6 |
| Join wrong | no column | 0 |
| Rows clean on every rubric field | 30 | 31 |

Counted from the notes' tags, with no column in the rubric: a country the words name with no country and no US state stored, 26 rows; two or more places in one row, 3 (G051, G053, G056, the same three as on 6 November); stored `mw_basis` unstated where the words give a tenant's share or a phase, 2 (G006, G018).

`join`: 0 wrong, and nothing to judge. No row of the 60 has an operator's site or a queue position attached (the table has 2 joined rows, both outside the sample; both read, both supported: Google at West Memphis, Arkansas, and Meta at Tulsa).

## The ten worst rows

1. G010 (F010): no state, no status ("Indiana utility NiSource for planned data center in the state"); `planned_year` 2028 is the power deal's start.
2. G032 (F032): the operator only; "NJ data center polluted for a year" and "unpermitted generator fleet" give a state, a status and a power source, none stored.
3. G053 (F053): "First Stargate Site", "Stargate Sites" and "halts Stargate UK" in one row, stored cancelled.
4. G051 (F051): a Memphis row stored announced; its site "increased Tennessee gas turbines"; the plan is the "Mississippi data center".
5. G056 (F056): "Infrastructure Region in Mexico" and "UAE data center struck" in one row, no status, no place.
6. G036 (F036): "Balearic Islands launches new data center": no operator, no status.
7. G055 (F055): "Super Micro to Build Third California Campus": not said to be a data center.
8. G057 (F057): "$19 billion data center lease deal with Anthropic": a lease, no site.
9. G040 (F040): "Plow $52 Billion Into French Data Centers": a country-wide plan.
10. G018 (F018): "build-out", "due to be delivered next year": no status, no year; the 222 MW is the first phase.

## Which classes fell, and why

**None fell by a mend.** The stored rows are the same extraction as on 6 November, so every difference in the table is the reader's: 9 rows are graded differently (`changed_since` in the CSV), the stored values behind them unchanged as far as this machine can show.

- Not a facility 5 to 4: G017 and G053 read as one facility each (an acquisition of one site; a first site with other stories folded in), G048 read as none ("Microsoft data centers expand in Wisconsin"). Reader.
- State 5 to 4: G029's words name no state ("San Jose", "Silicon Valley"). Reader.
- Power source 2 to 1: G010's "20-year power deal" with a utility is in `utility`. Reader.
- Timeline missed 2 to 1: G027's visible words give no year for the facility. Reader.
- Status missed 9 to 10: G018 and G054 added ("due to be delivered", "to build"), G024 dropped (no status word). Reader.

The mends of sessions 2236 to 2286 (`d2c6962c7`, `670ffff45`, `8ff5ed5f7`, `6f8c67562`, `ec9c6f11b`, `3afd7c30c`, `c497eaeda`, `02eca8835`) act on a new model answer only (`warehouse/datacenters/extract.py`, `main`, the loop over `facs`). The 163 rows extracted before them were never passed through those rules, and the 60 are among the 163.

## Outside the 60: the 32 rows the mended extractor wrote

Not part of the sample or its counts. 30 read (2 have a story that is not in today's `news_stories.csv`); grades in `runs/c910/facilities_supplement_32.csv`.

| Class | 60 rows of before the mends | 30 rows of after |
|---|---|---|
| Not a facility | 4 | 0 |
| State missed | 4 | 0 |
| Status missed | 10 | 0 |
| Two places in one row | 3 | 0 |
| Operator missed or wrong | 5 | 1 |
| Status wrong | 3 | 3 |
| Site missed | 1 | 3 |
| Power source missed | 1 | 1 |
| Utility wrong | 0 | 1 |
| MW wrong | 0 | 1 |
| Confidence too low | 6 | 2 |
| Clean on every rubric field | 31 | 19 |

- Fell on the new rows, consistent with the mend named: status missed (session 2263, `6f8c67562`, and the prompt's status words); state missed (session 2272, `ec9c6f11b`); not a facility and two places in one row (session 2236, `d2c6962c7`: one story gave two rows, X30 and X31); a country is stored on 16 project rows (sessions 2236, 2262, 2286); a tenant's share is stored as tenant on 2 (X12, X23).
- Did not fall: status wrong, 3 of 30. X29 is stored permitted and X23 announced; `facility_fields.status_from_words` reads exactly that from the cluster's words ("trees were cleared"; "plans global backbone expansion") and nothing from the evidence sentence (`runs/c910/facilities_wordrules.out`), so the word rule of session 2263 is the likely source; the run log is not on this machine. X13 is stored cancelled from "cancels ... community meeting": the model's answer or the same rule, cause not traced.
- New: site missed, 3 of 30 (a place given as "in Saemangeum", "Docklands", "outside Adelaide"): cause not traced.
- The country the extractor now stores is lost in the table the page reads: all 16 project rows with a country have an empty `country` in `datacenter_facilities`.

## What a code mend could remove

1. **The page's table drops the stated country.** `warehouse/derived/datacenter_facilities.py`, `facility`: `r["country"] = country_of(r["state"])` and `members` does not carry the news row's `country`. 16 rows today. Not ready as a patch: the page counts `country === "US"` and calls the rest no country (`site/lib/dctop.ts`), and `tests/test_session166_datacenters.py` holds the old rule; the sketch is below.
2. **The rows extracted before the mends never got the word rules.** `warehouse/datacenters/extract.py`, `main`, the closing loop ("place every facility"): for a row of `fields_version` upgraded with one story that no other row holds, apply `facility_country`, `facility_state`, `ff.status_from_words` and `ff.power_from_words` to its own words, as the loop over `facs` does. Read-only trial (`runs/c910/facilities_wordrules.py`): of 121 such rows the rules fill a country on 33, a state on 5, a status on 5, a power source on 1; on the 60 they fill a country on 19 (16 with one story), a state on 3, a status on 2 (G018, G041), a power source on 1 (G032). Not small: it rewrites stored rows without the model, so no patch is given.
3. **The country list has gaps.** `facility_country` reads `COUNTRIES` of `warehouse/deals/fields.py`, which has no Finland, Sweden, Russia, Denmark or Singapore (G008, G019, G024, G030 are not filled by the trial for that reason). The list is the deals' too, so the deals' fixtures decide.
4. **"cleared" as permitted.** `warehouse/datacenters/facility_fields.py`, `STATUS_WORDS`. Small; no test under `tests/` pins the word for a status. Not applied:

```diff
--- a/warehouse/datacenters/facility_fields.py
+++ b/warehouse/datacenters/facility_fields.py
@@ STATUS_WORDS = [
-    ("permitted", r"\bapprov(?:ed|es)\b|\bpermitted\b|\bgranted\b|\brezon\w*|\bcleared\b"),
+    ("permitted", r"\bapprov(?:ed|es)\b|\bpermitted\b|\bgranted\b|\brezon\w*|\bcleared (?:by|for|to)\b"),
```

The sketch for item 1 (not ready, see above; it keeps "US" for a stated US state only):

```diff
--- a/warehouse/derived/datacenter_facilities.py
+++ b/warehouse/derived/datacenter_facilities.py
@@ def members(log):
                         **{f: r[f] for f in NEWS_ONLY},
+                        stated_country="" if r.get("country", "") in ("US", "United States") else r.get("country", ""),
@@ def facility(g, now):
-    r["country"] = country_of(r["state"])
-    r["geo"] = f"US-{r['state']}" if r["country"] else ""
+    us = country_of(r["state"])
+    r["country"] = us or first("stated_country", by_news_first)
+    r["geo"] = f"US-{r['state']}" if us else ""
```

No mend in code reaches the rest: operator missed or wrong (5), status wrong (3, two of them on rows that fold two places), a non-facility kept (4), a status the rule's words do not cover ("launches", "to build", "to invest": adding them would misread "launches AI cloud unit" and "launches criminal probe"). Those need the rows sent again (`--reextract`, a model run).

## Could not do

- No new rows in the 60: the rule's fill is empty because all 60 earlier rows are present.
- No comparison of stored values with the table of 6 November: that table is not on this machine (`warehouse/output` is not in git). That the 60 are unchanged rests on `fields_version` and `extracted_at`.
- The source of a stored status on X13, X23 and X29 is not proven: the extraction logs of 12 and 13 November are not here.
- 2 of the 32 newer rows (X01, X02) were not read: their stories are not in today's `news_stories.csv`.
