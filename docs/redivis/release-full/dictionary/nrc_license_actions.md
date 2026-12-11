# `nrc_license_actions`

One reactor license renewal the NRC completed (or one withdrawn application), or one power uprate the NRC approved.

| | |
|---|---|
| Shape | events (nrc family; tier source) |
| Keys | event_id |
| Time | event_date is the renewed license's issue date, the uprate's approval date, or for the withdrawn application the date received (a date). |
| Span | 1977-09-09T00:00:00Z to 2026-04-02T00:00:00Z (event) |
| Rows | 236 in the staged file; 236 in coverage.csv; 236 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T20:36:10Z to 2026-10-23T20:36:12Z (each row's retrieved_at); header: Retrieved: 20261023T205539Z (UTC) by warehouse/connectors/nrc_license_actions.py |
| Revisions | A snapshot, written whole by each run from the two pages; a row the NRC removes leaves the table. vintage is each page's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWt; pct; the row's currency per MWh, unless the table's file says otherwise |
| Publishers | NRC |
| Source | U.S. Nuclear Regulatory Commission (NRC), Status of License Renewal Applications; Approved Applications for Power Uprates, https://www.nrc.gov/reactors/operating/licensing/renewal/applications.html |
| License | public (the NRC's website is a U.S. Government Work under federal copyright law, read 16). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/nrc_license_actions.md |

## Cite

U.S. Nuclear Regulatory Commission (NRC). Status of License Renewal Applications; Approved Applications for Power Uprates. Via the Energy Research Warehouse (ERW), table `nrc_license_actions`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Here: nrc:renewal:<plant slug>:<YYYYMMDD received> or nrc:uprate:<the NRC's number>. Type: text. for example nrc:renewal:arkansas_nuclear_one_1:20000201, nrc:renewal:arkansas_nuclear_one_2:20031015, nrc:renewal:beaver_valley_1_2:20070828; 236 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Type: date. earliest 1977-09-09, latest 2026-04-02; 175 distinct values (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Here: license_renewal (initial renewals) or power_uprate. Type: text. values: license_renewal, power_uprate (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Here: Always NRC. Type: text. values: NRC (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Unit: the row's currency per MWh, unless the table's file says otherwise. Type: empty. no cell holds a value (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: issued or withdrawn (renewals), approved (uprates). Type: text. values: approved, issued, withdrawn (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: nrc:license_renewals_uprates (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.nrc.gov/reactors/operating/licensing/power-uprates/status-power-apps/approved-applications.html, https://www.nrc.gov/reactors/operating/licensing/renewal/applications.html (read 2026-11-20). |
| `x_plant` | The plant and units as the NRC writes them (Calvert Cliffs 1 & 2) | none | Type: text. for example ANO-2, Arkansas Nuclear One 1, Arkansas Nuclear One 2; 156 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_application_received` | Renewals: the date the NRC received the renewal application | none | Type: date. earliest 1998-04-10, latest 2024-02-14; 59 distinct values (read 2026-11-20). An empty cell: An uprate row. The source's name: Application Received. |
| `x_extended_operation` | Renewals: the date each unit enters extended operation, as the NRC writes it (two-digit years kept) | none | Type: text. for example 01/16/27 (Unit 1) 02/09/29 (Unit 2), 01/18/14, 01/29/16 (Unit 1) 05/27/27 (Unit 2); 61 distinct values (read 2026-11-20). An empty cell: An uprate row, or the NRC gives none (Crystal River 3, Kewaunee, Pilgrim 1). The source's name: Date Entering Extended Operation. |
| `x_note` | Renewals: the page's notes for the row's footnote marks (a shutdown, a withdrawal, an earlier application) | none | Type: text. values: Fort Calhoun Station was permanently shut down on October 24, 2016., Kewaunee Power Station was permanently shut down on May 7, 2013., Oyster Creek Nuclear Generating Station was permanently shut down on September 7, 2018., Pilgrim 1 permanently shut down on May 31, 2019, The Crystal River Nuclear Generating Plant, Unit 3 application was withdrawn by the licensee on February 6, 2013. The facility was permanently shut down on February 20, 2013., The previous Diablo Canyon 1 & 2 license renewal application was submitted on November 7, 2018 and withdrawn by the licensee on March 7, 2018. On October 31, 2022, Pacific Gas and Electric sent in a letter to “Request to Resume Review of the Diablo Canyon Power Plant License Renewal Application or, Alternatively, for an Exemption from 10 CFR 2.109(b), Concerning a Timely Renewal Application. ” On March 2, 2023, the NRC granted the exemption., Vermont Yankee Nuclear Power Station was permanently shut down on December 29, 2014. (read 2026-11-20). An empty cell: The row carries no footnote mark. |
| `x_uprate_type` | Uprates: MU (measurement uncertainty recapture), S (stretch), E or E(1) (extended), as the NRC writes them | none | Type: text. values: E, E(1), MU, S (read 2026-11-20). An empty cell: A renewal row. The source's name: TYPE. |
| `x_uprate_pct` | Uprates: the increase as a percent of the unit's thermal power | pct | Unit: pct. Type: number. lowest 0.4, highest 20.0; 45 distinct values (read 2026-11-20). An empty cell: A renewal row. |
| `x_uprate_mwt` | Uprates: the increase in thermal megawatts (not electric) | MWt | Unit: MWt. Type: number. lowest 13.0, highest 579.0; 81 distinct values (read 2026-11-20). An empty cell: A renewal row. The source's name: MWt. |
| `x_accession` | Uprates: the ADAMS (NRC document library) accession number as printed; 8 older numbers end in '*' | none | Type: text. for example 7907180064*, 7907240100*, 8008280223*; 119 distinct values (read 2026-11-20). An empty cell: A renewal row. |
| `x_link` | Renewals: the row's NRC page | none | Type: text. for example https://www.nrc.gov/licensing-applications/power-reactor-licensing/arkansas-nuclear-one-unit-1--license-renewal-application, https://www.nrc.gov/licensing-applications/power-reactor-licensing/arkansas-nuclear-one-unit-2---license-renewal-application, https://www.nrc.gov/licensing-applications/power-reactor-licensing/beaver-valley-power-station---license-renewal-application; 64 distinct values (read 2026-11-20). An empty cell: An uprate row. |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T20:36:10Z, 2026-10-23T20:36:12Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The page's last-modified time (UTC): one for the renewal page, one for the uprate page. Type: utc time. values: 2026-10-23T19:36:07Z, 2026-10-23T19:51:29Z (read 2026-11-20). |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/nrc_license_actions.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
