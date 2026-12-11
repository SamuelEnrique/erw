# `attention_story_links`

One classified news story behind the Attention and Friction indices: its week, sector, place, opposition, kind, tone and link.

| | |
|---|---|
| Shape | events (erw_derived family; tier model_extracted) |
| Keys | event_id |
| Time | event_date is the story's publish time, UTC; week is the Monday 00:00Z of its week. |
| Span | 2026-10-05T17:03:00Z to 2026-11-17T12:00:00Z (event) |
| Rows | 8,120 in the staged file; 8,120 in coverage.csv; 8,120 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-16T09:23:15Z to 2026-11-30T05:54:28Z (each row's retrieved_at); header: Retrieved: 20261130T055427Z (UTC) by warehouse/derived/attention_index.py |
| Revisions | Merged by event_id on each run, the newest classification of a story kept (by classified_at); rows of earlier runs not rewritten are kept. |
| Staged from | this machine's warehouse/output |
| Units | MW; the row's currency per MWh, unless the table's file says otherwise |
| Publishers | the ERW's own work |
| Source | Energy Research Warehouse (ERW), The Attention and Friction indices: coverage and opposition by week, sector and place, from the classified news stories (the ERW's own derivation), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/attention.md |
| License | public. Only links, metadata and the model's own fields; no outlet text. The internal table news_stories holds titles and summaries. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/attention.md |

## Cite

Energy Research Warehouse (ERW). The Attention and Friction indices: coverage and opposition by week, sector and place, from the classified news stories (the ERW's own derivation). Via the Energy Research Warehouse (ERW), table `attention_story_links`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Here: attn:<the story's news id>. Type: text. for example attn:0007c90d93793ce0, attn:0010e7ad3689a2d6, attn:00111d8c171a3b8b; more than 5000 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Here: The story's publish time, UTC (YYYY-MM-DDTHH:MM:SSZ). Type: utc time. earliest 2026-10-05T17:03:00Z, latest 2026-11-17T12:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Here: attention_link on every row. Type: text. values: attention_link (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Here: Not filled: no cell holds a value. Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Here: Not filled: no cell holds a value. Unit: the row's currency per MWh, unless the table's file says otherwise. Type: empty. no cell holds a value (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Here: The story's outlet, as the news corpus holds it. Type: text. for example ANS Nuclear Newswire, Bloomberg, Bloomberg.com; 48 distinct values (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://electrek.co/2026/10/05/byds-flagship-suv-topped-10000-sales-3-months-straight/, https://electrek.co/2026/10/05/department-of-war-drafts-ev-battery-factory-into-military-drone-duty-with-75m-grant/, https://electrek.co/2026/10/05/hyundai-testing-smaller-ev-could-be-ioniq-4-video/; more than 5000 distinct values (read 2026-11-20). |
| `story_event_id` | The story's event_id in news_stories (news:<id>) | none | Type: text. for example news:0007c90d93793ce0, news:0010e7ad3689a2d6, news:00111d8c171a3b8b; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. |
| `week` | The Monday 00:00Z (UTC) of the week the story was published in | none | Type: utc time. values: 2026-10-05T00:00:00Z, 2026-10-12T00:00:00Z, 2026-10-19T00:00:00Z, 2026-10-26T00:00:00Z, 2026-11-02T00:00:00Z, 2026-11-16T00:00:00Z (read 2026-11-20). An empty cell: never empty. |
| `sector` | What the story is mainly about, as the model classified it: one of the seven index sectors (datacenters, transmission, gas, nuclear, solar_wind, storage, oil_lng), other_energy, or not_energy | none | Type: text. values: datacenters, gas, not_energy, nuclear, oil_lng, other_energy, solar_wind, storage, transmission (read 2026-11-20). An empty cell: never empty. |
| `us` | true when the story is about the United States (a US place, a US company's US project, a federal or state action), else false | none | Type: boolean. values: false, true (read 2026-11-20). An empty cell: never empty. |
| `state` | The one US state the story is mainly about, postal code | none | Type: text. for example AK, AL, AR; 49 distinct values (read 2026-11-20). An empty cell: No state, several states, or a story not about the US. |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> where the story names one state, US where it is about the United States, else empty. Type: text. for example US, US-AK, US-AL; 50 distinct values (read 2026-11-20). |
| `place` | The county, city or metro the text names as the project's or dispute's place, as written | none | Type: text. for example Adelaide, Aiken, Albuquerque; 185 distinct values (read 2026-11-20). An empty cell: The text names no such place. |
| `place_kind` | The kind of the named place: county, city or metro | none | Type: text. values: city, county, metro (read 2026-11-20). An empty cell: No place named. |
| `opposition` | true when the story reports opposition to an energy or data center project, plant, line, pipeline, policy, permit, lease or rate, else false | none | Type: boolean. values: false, true (read 2026-11-20). An empty cell: never empty. |
| `kind` | The main kind of opposition reported: moratorium, lawsuit, protest, permit_denied, rate_case, political_opposition, other_opposition, or none | none | Type: text. values: lawsuit, moratorium, none, other_opposition, permit_denied, political_opposition, protest, rate_case (read 2026-11-20). An empty cell: never empty. |
| `tone` | The story's tone toward what it covers: -1 negative, 0 neutral or mixed, 1 positive | none | Type: integer. values: -1, 0, 1 (read 2026-11-20). An empty cell: never empty. |
| `headline` | The story's headline in the ERW's own words: the news scorer's where it read the story, else the classifier model's neutral headline of at most fourteen words | none | Type: text. for example $67.8 billion in Asian LNG-to-power projects scrapped or stalled since 2021, 120K customers without power in Southeastern US after Hurricane Isaias, 121 Gulf platforms evacuated as Isaias strengthens; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. |
| `scorer_sector` | The sector the news scorer gave the story, in the scorer's own vocabulary (capital, company, datacenter_power, deal, gas and others) | none | Type: text. values: capital, company, datacenter_power, deal, gas, generation, geopolitics, grid_conditions, hydrogen, interconnection, lng, nuclear, oil, other, policy, power_prices, ppa, renewables, storage, transmission, transport (read 2026-11-20). An empty cell: The news scorer holds no score for the story. |
| `significance` | The news scorer's significance score of the story (stories it scored 0 are not sent to the classifier) | none | Type: integer. values: 1, 2, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: The news scorer holds no score for the story. |
| `model_id` | The model that classified the story | none | Type: text. values: claude-sonnet-5-5 (read 2026-11-20). An empty cell: never empty. |
| `prompt_version` | The version of the classifier's prompt the story was classified with | none | Type: integer. values: 2 (read 2026-11-20). An empty cell: never empty. |
| `classified_at` | When the story was classified, UTC | none | Type: utc time. values: 2026-11-06T19:58:37Z, 2026-11-06T20:16:40Z (read 2026-11-20). An empty cell: never empty. |
| `fixed` | Names any value of the model's answer that the code emptied or set to the neutral value when normalising it | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Nothing was changed (no cell holds a value). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-16T09:23:15Z, 2026-11-16T09:24:19Z (read 2026-11-20). |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/attention_story_links.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
