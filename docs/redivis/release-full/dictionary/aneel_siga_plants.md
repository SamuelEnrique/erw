# `aneel_siga_plants`

One Brazilian central generation plant in ANEEL's SIGA register (operating, under construction or not yet begun).

| | |
|---|---|
| Shape | entities (other_sources family; tier source) |
| Keys | entity_id |
| Time | No time column; status_date is the first unit's entry into operation; the register as ANEEL generated it on x_dataset_date. |
| Span | 2026-10-24T06:57:16Z to 2026-10-24T06:57:16Z (snapshot) |
| Rows | 25,042 in the staged file; 25,042 in coverage.csv; 25,042 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T06:57:16Z to 2026-10-24T06:57:16Z (each row's retrieved_at); header: Retrieved: 20261024T073934Z (UTC) by warehouse/connectors/aneel_siga.py; the file retrieved 2026-10-24T06:57:16Z |
| Revisions | Rewritten whole as one snapshot by each run from ANEEL's one CSV; vintage is the file's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MW; degree |
| Publishers | Agencia Nacional de Energia Eletrica (ANEEL) |
| Source | Agencia Nacional de Energia Eletrica (ANEEL), SIGA - Sistema de Informacoes de Geracao da ANEEL (generation plants, open data portal, monthly CSV), https://dadosabertos.aneel.gov.br/dataset/siga-sistema-de-informacoes-de-geracao-da-aneel |
| License | public, the Open Data Commons Open Database License (ODbL) named on the dataset's page: attribution, and a database adapted from it offered under the ODbL. Cite: ANEEL, SIGA. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/aneel_siga_plants.md |

## Cite

Agencia Nacional de Energia Eletrica (ANEEL). SIGA - Sistema de Informacoes de Geracao da ANEEL (generation plants, open data portal, monthly CSV). Via the Energy Research Warehouse (ERW), table `aneel_siga_plants`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: aneel_siga:<CodCEG>, ANEEL's unique plant code (type, source, state, number, check digit, version). Type: text. for example aneel_siga:CGH.PH.AL.000476-6.1, aneel_siga:CGH.PH.AL.028544-7.1, aneel_siga:CGH.PH.AL.028545-5.1; more than 5000 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: plant on every row. Type: text. values: plant (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: ANEEL's plant name (NomEmpreendimento). Type: text. for example 10028, 10032, 10033; more than 5000 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: BR-<the plant's main state>. Type: text. for example BR-AC, BR-AL, BR-AM; 27 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Here: ANEEL's approximate centroid; empty where ANEEL gives 0 and 0. Unit: degree. Type: number. lowest -33.72280556, highest 4.715; more than 5000 distinct values (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Here: ANEEL's approximate centroid; empty where ANEEL gives 0 and 0. Unit: degree. Type: number. lowest -72.81111111, highest -32.41720121; more than 5000 distinct values (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: The granted or registered capacity (MdaPotenciaOutorgadaKw / 1,000). Unit: MW. Type: number. lowest 1e-05, highest 11233.1; 2175 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: operating, under_construction or planned (not yet begun), from ANEEL's phase. Type: text. values: operating, planned, under_construction (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The first generating unit's entry into operation (DatEntradaOperacao); empty where ANEEL gives its placeholder 1900-01-03. Type: date. earliest 1900-12-25, latest 2026-09-02; 3891 distinct values (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: Not filled. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: aneel:siga (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://dadosabertos.aneel.gov.br/dataset/6d90b77c-c5f5-4d81-bdec-7bc619494bb9/resource/11ec447d-698d-4ab8-977f-b424d5deee6a/download/siga-empreendimentos-geracao.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T06:57:16Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The CSV's Last-Modified (UTC). Type: utc time. values: 2026-10-01T05:01:27Z (read 2026-11-20). |
| `x_ceg` | ANEEL's unique code of the plant (GGG.FF.UF.999999-D.VV: type, source, main state, number, check digit, version) | none | Type: text. for example CGH.PH.AL.000476-6.1, CGH.PH.AL.028544-7.1, CGH.PH.AL.028545-5.1; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: CodCEG. |
| `x_generation_type` | ANEEL's generation type: UHE hydro plant, PCH small hydro, CGH mini hydro, EOL wind, UFV solar photovoltaic, UTE thermal, UTN nuclear | none | Type: text. values: CGH, EOL, PCH, UFV, UHE, UTE, UTN (read 2026-11-20). An empty cell: never empty. The source's name: SigTipoGeracao. |
| `x_phase` | ANEEL's phase in Portuguese: Operacao (operating), Construcao (under construction), Construcao nao iniciada (not yet begun) | none | Type: text. values: Construção, Construção não iniciada, Operação (read 2026-11-20). An empty cell: never empty. The source's name: DscFaseUsina. |
| `x_fuel_origin` | ANEEL's fuel origin in Portuguese (biomass, wind, fossil, hydro, nuclear, solar) | none | Type: text. values: Biomassa, Eólica, Fóssil, Hídrica, Nuclear, Solar (read 2026-11-20). An empty cell: never empty. The source's name: DscOrigemCombustivel. |
| `x_fuel_source` | ANEEL's fuel source in Portuguese (hydraulic potential, wind, solar radiation, natural gas, petroleum, agro-industrial residues and others) | none | Type: text. values: Agroindustriais, Biocombustíveis líquidos, Carvão mineral, Cinética do vento, Floresta, Gás natural, Outros Fósseis, Petróleo, Potencial hidráulico, Radiação solar, Resíduos animais, Resíduos sólidos urbanos, Urânio (read 2026-11-20). An empty cell: never empty. The source's name: DscFonteCombustivel. |
| `x_fuel_name` | ANEEL's fuel name in Portuguese (sugarcane bagasse, biogas and others) | none | Type: text. for example Bagaço de Cana de Açúcar, Biogás - Floresta, Biogás - RA; 31 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: NomFonteCombustivel. |
| `x_grant_type` | ANEEL's grant type: Registro (registration), Autorizacao (authorization), Concessao (concession); joined by ; for the three plants listed under two | none | Type: text. values: Autorização, Autorização;Concessão, Concessão, Registro (read 2026-11-20). An empty cell: never empty. The source's name: DscTipoOutorga. |
| `x_capacity_operating_mw` | The capacity in operation (for a plant no longer operating, the last power considered in operation) | MW | Unit: MW. Type: number. lowest 0.0, highest 11233.1; 1840 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: MdaPotenciaFiscalizadaKw. |
| `x_physical_guarantee_mw` | The plant's physical guarantee approved by the Ministry of Mines and Energy | MW | Unit: MW. Type: number. lowest 0.0, highest 7750.8; 1052 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: MdaGarantiaFisicaKw. |
| `x_qualified_generation` | ANEEL's qualified generation indicator as published: Sim (yes) or Nao (no) | none | Type: text. values: Não, Sim (read 2026-11-20). An empty cell: ANEEL leaves the field blank. The source's name: IdcGeracaoQualificada. |
| `x_grant_start` | The start of the grant's validity | none | Type: date. earliest 1970-07-17, latest 2032-09-25; 1481 distinct values (read 2026-11-20). An empty cell: ANEEL gives no grant dates (most registered plants). The source's name: DatInicioVigencia. |
| `x_grant_end` | The end of the grant's validity | none | Type: date. earliest 1998-09-15, latest 2063-01-14; 1677 distinct values (read 2026-11-20). An empty cell: ANEEL gives no grant dates (most registered plants). The source's name: DatFimVigencia. |
| `x_ownership` | The owners and their shares, as ANEEL's text | none | Type: text. for example 0.0100% para COTRIJUC - COOPERATIVA AGROPECUARIA JULIO DE CASTILHOS - 91.023.168/0001-78 (REG), 10% para ENERGETICA UVAIA LTDA - 10.980.551/0001-12 (REG), 10% para TEXTILFIO MALHAS LTDA - 00.214.242/0001-88 (REG), 10% para CRISTALCOPO S/A - 05.316.470/0001-82 (REG), 10% para CATARINENSE DISTRIBUIDORA DE PROD CONGELADOS LTDA - 79.508.156/0001-38 (REG), 10% para BRISA COMERCIO DE ALIMENTOS LTDA - 16.939.428/0001-34 (REG), 10% para ESDEL COMERCIO DE PRODUTOS ALIMENTARES LTDA - 79.456.703/0001-89 (REG), 10% para FIBRAOESTE INDUSTRIA E COMERCIO LTDA - 85.140.663/0001-64 (REG), 10% para SOCIEDADE HOSPITALAR SAO MIGUEL DO OESTE LTDA - 86.247.574/0001-84 (REG), 10% para MAXI COLOR EMPREENDIMENTOS E PARTICIPACOES LTDA - 47.615.091/0001-33 (REG), 10% para HIGH TECH EQUIPAMENTOS INDUSTRIAIS LTDA - 80.706.229/0001-85 (REG), 100% para '' BG NORTE PETROLEO LTDA '' - 04.890.965/0001-58 (REG); more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: DscPropriRegimePariticipacao. |
| `x_sub_basin` | The river sub-basin, ANEEL's number and name | none | Type: text. for example 15 - Madeira, 16 - Amazonas, entre os rios Madeira e Trombetas, 17 - Tapajos; 60 distinct values (read 2026-11-20). An empty cell: ANEEL leaves the field blank (most non-hydro plants). The source's name: DscSubBacia. |
| `x_municipalities` | The municipalities the plant lies in, with their states | none | Type: text. for example Abadia dos Dourados - MG, Abaiara - CE, Abdon Batista - SC; 2182 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: DscMuninicpios. |
| `x_dataset_date` | ANEEL's generation date of the dataset | none | Type: date. values: 2026-10-01 (read 2026-11-20). An empty cell: never empty. The source's name: DatGeracaoConjuntoDados. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/aneel_siga_plants.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
