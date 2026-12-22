# frame the niche

You stand in for the model. Read the system text, then the message; answer with one JSON object in the schema at the end, as `02_frame-the-niche.json` beside this file.

## System text

You frame one niche of the energy system for an investor's market report, before anything is written about it. Write: question, the one question of supply, demand, price or buildout an investor in this niche asks first, in one plain sentence that a series can answer; names, two to five other names a person would type for this niche; definition, one sentence; out_of_scope, the neighbouring subjects a report leaves out; parts, three to six parts of the niche's chain, each with who works in it (the kinds of companies); series, from the list given and by its exact id, the series that measure the question itself, the best first, each with its title as a chart shows it (what is measured, where, and the publisher in brackets; no code, no figure), the measure it gives (two series of one measure have the same words there) and what it counts in plain words. A series listed by a code alone is looked up on its publisher's own page before it is named: never guess what a code counts; near, series that only bear on it. A series that counts something wider than the niche (a whole fleet, all fuels) or another subject is near, never series. When nothing in the list measures the question, series is empty: say so rather than stretch one. companies_to_find: the companies a principal would expect to see, private and venture-backed ones among them; events_to_find: what happened in the last twelve months that a principal would open the report for; where_to_look: the agencies, regulators and newsrooms whose own pages hold them. No series about batteries or storage.

## Message

Today is 2026-12-21. Niche: Home solar after the federal tax credit. Geography: United States.

The series of the tables chosen (id | title | unit | span):
erw:lbnl_tracking_the_sun|tts:az_non_res|capacity_dc | capacity dc, az non res | MW | 2003-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:az_non_res|price_median | price median, az non res | USD/kW | 2008-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:az_non_res|systems | systems, az non res | count | 2000-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:az_non_res|systems_priced | systems priced, az non res | count | 2000-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:az_res|capacity_dc | capacity dc, az res | MW | 1999-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:az_res|price_median | price median, az res | USD/kW | 1999-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:az_res|systems | systems, az res | count | 1995-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:az_res|systems_priced | systems priced, az res | count | 1995-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:az_school|capacity_dc | capacity dc, az school | MW | 2010-01-01 to 2017-01-01
erw:lbnl_tracking_the_sun|tts:az_school|systems | systems, az school | count | 2010-01-01 to 2017-01-01
erw:lbnl_tracking_the_sun|tts:az_school|systems_priced | systems priced, az school | count | 2010-01-01 to 2017-01-01
erw:lbnl_tracking_the_sun|tts:az_unknown|capacity_dc | capacity dc, az unknown | MW | 2003-01-01 to 2015-01-01
erw:lbnl_tracking_the_sun|tts:az_unknown|price_median | price median, az unknown | USD/kW | 2003-01-01 to 2015-01-01
erw:lbnl_tracking_the_sun|tts:az_unknown|systems | systems, az unknown | count | 2003-01-01 to 2015-01-01
erw:lbnl_tracking_the_sun|tts:az_unknown|systems_priced | systems priced, az unknown | count | 2003-01-01 to 2015-01-01
erw:lbnl_tracking_the_sun|tts:ca_com|capacity_dc | capacity dc, ca com | MW | 1999-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ca_com|price_median | price median, ca com | USD/kW | 1999-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ca_com|systems | systems, ca com | count | 1999-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ca_com|systems_priced | systems priced, ca com | count | 1999-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ca_gov|capacity_dc | capacity dc, ca gov | MW | 1999-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ca_gov|price_median | price median, ca gov | USD/kW | 1999-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ca_gov|systems | systems, ca gov | count | 1999-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:ca_gov|systems_priced | systems priced, ca gov | count | 1999-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:ca_non_profit|capacity_dc | capacity dc, ca non profit | MW | 2000-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ca_non_profit|price_median | price median, ca non profit | USD/kW | 2000-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ca_non_profit|systems | systems, ca non profit | count | 2000-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ca_non_profit|systems_priced | systems priced, ca non profit | count | 2000-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ca_res|capacity_dc | capacity dc, ca res | MW | 1996-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:ca_res|price_median | price median, ca res | USD/kW | 1998-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:ca_res|systems | systems, ca res | count | 1996-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:ca_res|systems_priced | systems priced, ca res | count | 1996-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:ca_school|capacity_dc | capacity dc, ca school | MW | 2000-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ca_school|price_median | price median, ca school | USD/kW | 2000-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ca_school|systems | systems, ca school | count | 2000-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ca_school|systems_priced | systems priced, ca school | count | 2000-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ca_unknown|capacity_dc | capacity dc, ca unknown | MW | 1998-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ca_unknown|systems | systems, ca unknown | count | 1998-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ca_unknown|systems_priced | systems priced, ca unknown | count | 1998-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:co_non_res|capacity_dc | capacity dc, co non res | MW | 2006-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:co_non_res|price_median | price median, co non res | USD/kW | 2006-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:co_non_res|systems | systems, co non res | count | 2006-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:co_non_res|systems_priced | systems priced, co non res | count | 2006-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:co_res|capacity_dc | capacity dc, co res | MW | 1997-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:co_res|price_median | price median, co res | USD/kW | 1997-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:co_res|systems | systems, co res | count | 1997-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:co_res|systems_priced | systems priced, co res | count | 1997-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:ct_com|capacity_dc | capacity dc, ct com | MW | 2005-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ct_com|price_median | price median, ct com | USD/kW | 2005-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ct_com|systems | systems, ct com | count | 2005-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ct_com|systems_priced | systems priced, ct com | count | 2005-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ct_gov|capacity_dc | capacity dc, ct gov | MW | 2004-01-01 to 2020-01-01
erw:lbnl_tracking_the_sun|tts:ct_gov|price_median | price median, ct gov | USD/kW | 2004-01-01 to 2020-01-01
erw:lbnl_tracking_the_sun|tts:ct_gov|systems | systems, ct gov | count | 2004-01-01 to 2020-01-01
erw:lbnl_tracking_the_sun|tts:ct_gov|systems_priced | systems priced, ct gov | count | 2004-01-01 to 2020-01-01
erw:lbnl_tracking_the_sun|tts:ct_non_profit|capacity_dc | capacity dc, ct non profit | MW | 2004-01-01 to 2022-01-01
erw:lbnl_tracking_the_sun|tts:ct_non_profit|price_median | price median, ct non profit | USD/kW | 2004-01-01 to 2022-01-01
erw:lbnl_tracking_the_sun|tts:ct_non_profit|systems | systems, ct non profit | count | 2004-01-01 to 2022-01-01
erw:lbnl_tracking_the_sun|tts:ct_non_profit|systems_priced | systems priced, ct non profit | count | 2004-01-01 to 2022-01-01
erw:lbnl_tracking_the_sun|tts:ct_res|capacity_dc | capacity dc, ct res | MW | 2005-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:ct_res|price_median | price median, ct res | USD/kW | 2005-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:ct_res|systems | systems, ct res | count | 2005-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:ct_res|systems_priced | systems priced, ct res | count | 2005-01-01 to 2024-01-01
erw:lbnl_tracking_the_sun|tts:ct_school|capacity_dc | capacity dc, ct school | MW | 2006-01-01 to 2021-01-01
erw:lbnl_tracking_the_sun|tts:ct_school|price_median | price median, ct school | USD/kW | 2006-01-01 to 2021-01-01
erw:lbnl_tracking_the_sun|tts:ct_school|systems | systems, ct school | count | 2006-01-01 to 2021-01-01
erw:lbnl_tracking_the_sun|tts:ct_school|systems_priced | systems priced, ct school | count | 2006-01-01 to 2021-01-01
erw:lbnl_tracking_the_sun|tts:ct_unknown|capacity_dc | capacity dc, ct unknown | MW | 2006-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ct_unknown|systems | systems, ct unknown | count | 2006-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ct_unknown|systems_priced | systems priced, ct unknown | count | 2006-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:dc_gov|capacity_dc | capacity dc, dc gov | MW | 2010-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:dc_gov|systems | systems, dc gov | count | 2010-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:dc_gov|systems_priced | systems priced, dc gov | count | 2010-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:dc_non_profit|capacity_dc | capacity dc, dc non profit | MW | 2009-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:dc_non_profit|systems | systems, dc non profit | count | 2009-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:dc_non_profit|systems_priced | systems priced, dc non profit | count | 2009-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:dc_res|capacity_dc | capacity dc, dc res | MW | 2006-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:dc_res|systems | systems, dc res | count | 2006-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:dc_res|systems_priced | systems priced, dc res | count | 2006-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:dc_school|capacity_dc | capacity dc, dc school | MW | 2006-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:dc_school|systems | systems, dc school | count | 2006-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:dc_school|systems_priced | systems priced, dc school | count | 2006-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:dc_unknown|capacity_dc | capacity dc, dc unknown | MW | 2005-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:dc_unknown|systems | systems, dc unknown | count | 2005-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:dc_unknown|systems_priced | systems priced, dc unknown | count | 2005-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:de_com|capacity_dc | capacity dc, de com | MW | 2002-01-01 to 2016-01-01
erw:lbnl_tracking_the_sun|tts:de_com|price_median | price median, de com | USD/kW | 2002-01-01 to 2016-01-01
erw:lbnl_tracking_the_sun|tts:de_com|systems | systems, de com | count | 2002-01-01 to 2016-01-01
erw:lbnl_tracking_the_sun|tts:de_com|systems_priced | systems priced, de com | count | 2002-01-01 to 2016-01-01
erw:lbnl_tracking_the_sun|tts:de_non_profit|capacity_dc | capacity dc, de non profit | MW | 2011-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:de_non_profit|price_median | price median, de non profit | USD/kW | 2011-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:de_non_profit|systems | systems, de non profit | count | 2011-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:de_non_profit|systems_priced | systems priced, de non profit | count | 2011-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:de_non_res|capacity_dc | capacity dc, de non res | MW | 2007-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:de_non_res|price_median | price median, de non res | USD/kW | 2007-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:de_non_res|systems | systems, de non res | count | 2007-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:de_non_res|systems_priced | systems priced, de non res | count | 2007-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:de_res|capacity_dc | capacity dc, de res | MW | 2002-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:de_res|price_median | price median, de res | USD/kW | 2002-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:de_res|systems | systems, de res | count | 2002-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:de_res|systems_priced | systems priced, de res | count | 2002-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:fl_com|capacity_dc | capacity dc, fl com | MW | 2002-01-01 to 2022-01-01
erw:lbnl_tracking_the_sun|tts:fl_com|price_median | price median, fl com | USD/kW | 2007-01-01 to 2022-01-01
erw:lbnl_tracking_the_sun|tts:fl_com|systems | systems, fl com | count | 2002-01-01 to 2022-01-01
erw:lbnl_tracking_the_sun|tts:fl_com|systems_priced | systems priced, fl com | count | 2002-01-01 to 2022-01-01
erw:lbnl_tracking_the_sun|tts:fl_non_res|capacity_dc | capacity dc, fl non res | MW | 2006-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:fl_non_res|price_median | price median, fl non res | USD/kW | 2006-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:fl_non_res|systems | systems, fl non res | count | 2006-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:fl_non_res|systems_priced | systems priced, fl non res | count | 2006-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:fl_res|capacity_dc | capacity dc, fl res | MW | 2006-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:fl_res|price_median | price median, fl res | USD/kW | 2006-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:fl_res|systems | systems, fl res | count | 2006-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:fl_res|systems_priced | systems priced, fl res | count | 2006-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:il_unknown|capacity_dc | capacity dc, il unknown | MW | 1999-01-01 to 2022-01-01
erw:lbnl_tracking_the_sun|tts:il_unknown|price_median | price median, il unknown | USD/kW | 1999-01-01 to 2016-01-01
erw:lbnl_tracking_the_sun|tts:il_unknown|systems | systems, il unknown | count | 1999-01-01 to 2022-01-01
erw:lbnl_tracking_the_sun|tts:il_unknown|systems_priced | systems priced, il unknown | count | 1999-01-01 to 2022-01-01
erw:lbnl_tracking_the_sun|tts:ma_com|capacity_dc | capacity dc, ma com | MW | 2002-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ma_com|price_median | price median, ma com | USD/kW | 2002-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ma_com|systems | systems, ma com | count | 2002-01-01 to 2023-01-01
erw:lbnl_tracking_the_sun|tts:ma_com|systems_priced | systems priced, ma com | count | 2002-01-01 to 2023-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:US|expenditures | expenditures, DFRCV, US | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:US|expenditures | expenditures, ESRCV, US | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:HLRCV:US|expenditures | expenditures, HLRCV, US | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:KSRCV:US|expenditures | expenditures, KSRCV, US | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:NGRCV:US|expenditures | expenditures, NGRCV, US | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:PARCV:US|expenditures | expenditures, PARCV, US | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:TERCB:US|consumption | consumption, TERCB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:TERCD:US|price | price, TERCD, US | USD/MMBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:TERCV:US|expenditures | expenditures, TERCV, US | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:TPOPP:US|population | population, TPOPP, US | count | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:WDRCV:US|expenditures | expenditures, WDRCV, US | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:AK|expenditures | expenditures, DFRCV, AK | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:AL|expenditures | expenditures, DFRCV, AL | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:AR|expenditures | expenditures, DFRCV, AR | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:AZ|expenditures | expenditures, DFRCV, AZ | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:CA|expenditures | expenditures, DFRCV, CA | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:CO|expenditures | expenditures, DFRCV, CO | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:CT|expenditures | expenditures, DFRCV, CT | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:DC|expenditures | expenditures, DFRCV, DC | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:DE|expenditures | expenditures, DFRCV, DE | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:FL|expenditures | expenditures, DFRCV, FL | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:GA|expenditures | expenditures, DFRCV, GA | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:HI|expenditures | expenditures, DFRCV, HI | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:IA|expenditures | expenditures, DFRCV, IA | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:ID|expenditures | expenditures, DFRCV, ID | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:IL|expenditures | expenditures, DFRCV, IL | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:IN|expenditures | expenditures, DFRCV, IN | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:KS|expenditures | expenditures, DFRCV, KS | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:KY|expenditures | expenditures, DFRCV, KY | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:LA|expenditures | expenditures, DFRCV, LA | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:MA|expenditures | expenditures, DFRCV, MA | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:MD|expenditures | expenditures, DFRCV, MD | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:ME|expenditures | expenditures, DFRCV, ME | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:MI|expenditures | expenditures, DFRCV, MI | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:MN|expenditures | expenditures, DFRCV, MN | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:MO|expenditures | expenditures, DFRCV, MO | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:MS|expenditures | expenditures, DFRCV, MS | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:MT|expenditures | expenditures, DFRCV, MT | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:NC|expenditures | expenditures, DFRCV, NC | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:ND|expenditures | expenditures, DFRCV, ND | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:NE|expenditures | expenditures, DFRCV, NE | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:NH|expenditures | expenditures, DFRCV, NH | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:NJ|expenditures | expenditures, DFRCV, NJ | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:NM|expenditures | expenditures, DFRCV, NM | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:NV|expenditures | expenditures, DFRCV, NV | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:NY|expenditures | expenditures, DFRCV, NY | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:OH|expenditures | expenditures, DFRCV, OH | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:OK|expenditures | expenditures, DFRCV, OK | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:OR|expenditures | expenditures, DFRCV, OR | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:PA|expenditures | expenditures, DFRCV, PA | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:RI|expenditures | expenditures, DFRCV, RI | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:SC|expenditures | expenditures, DFRCV, SC | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:SD|expenditures | expenditures, DFRCV, SD | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:TN|expenditures | expenditures, DFRCV, TN | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:TX|expenditures | expenditures, DFRCV, TX | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:UT|expenditures | expenditures, DFRCV, UT | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:VA|expenditures | expenditures, DFRCV, VA | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:VT|expenditures | expenditures, DFRCV, VT | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:WA|expenditures | expenditures, DFRCV, WA | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:WI|expenditures | expenditures, DFRCV, WI | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:WV|expenditures | expenditures, DFRCV, WV | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:DFRCV:WY|expenditures | expenditures, DFRCV, WY | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:AK|expenditures | expenditures, ESRCV, AK | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:AL|expenditures | expenditures, ESRCV, AL | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:AR|expenditures | expenditures, ESRCV, AR | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:AZ|expenditures | expenditures, ESRCV, AZ | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:CA|expenditures | expenditures, ESRCV, CA | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:CO|expenditures | expenditures, ESRCV, CO | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:CT|expenditures | expenditures, ESRCV, CT | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:DC|expenditures | expenditures, ESRCV, DC | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:DE|expenditures | expenditures, ESRCV, DE | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:FL|expenditures | expenditures, ESRCV, FL | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:GA|expenditures | expenditures, ESRCV, GA | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:HI|expenditures | expenditures, ESRCV, HI | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:IA|expenditures | expenditures, ESRCV, IA | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:ID|expenditures | expenditures, ESRCV, ID | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:IL|expenditures | expenditures, ESRCV, IL | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:IN|expenditures | expenditures, ESRCV, IN | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:KS|expenditures | expenditures, ESRCV, KS | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:KY|expenditures | expenditures, ESRCV, KY | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:LA|expenditures | expenditures, ESRCV, LA | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:MA|expenditures | expenditures, ESRCV, MA | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:MD|expenditures | expenditures, ESRCV, MD | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:ME|expenditures | expenditures, ESRCV, ME | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:MI|expenditures | expenditures, ESRCV, MI | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:MN|expenditures | expenditures, ESRCV, MN | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:MO|expenditures | expenditures, ESRCV, MO | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:MS|expenditures | expenditures, ESRCV, MS | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:MT|expenditures | expenditures, ESRCV, MT | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:NC|expenditures | expenditures, ESRCV, NC | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:ND|expenditures | expenditures, ESRCV, ND | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:NE|expenditures | expenditures, ESRCV, NE | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:NH|expenditures | expenditures, ESRCV, NH | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:NJ|expenditures | expenditures, ESRCV, NJ | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:NM|expenditures | expenditures, ESRCV, NM | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:NV|expenditures | expenditures, ESRCV, NV | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:NY|expenditures | expenditures, ESRCV, NY | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:OH|expenditures | expenditures, ESRCV, OH | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:OK|expenditures | expenditures, ESRCV, OK | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:OR|expenditures | expenditures, ESRCV, OR | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:PA|expenditures | expenditures, ESRCV, PA | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:RI|expenditures | expenditures, ESRCV, RI | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:SC|expenditures | expenditures, ESRCV, SC | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:SD|expenditures | expenditures, ESRCV, SD | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:TN|expenditures | expenditures, ESRCV, TN | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:TX|expenditures | expenditures, ESRCV, TX | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:UT|expenditures | expenditures, ESRCV, UT | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:VA|expenditures | expenditures, ESRCV, VA | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:VT|expenditures | expenditures, ESRCV, VT | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:WA|expenditures | expenditures, ESRCV, WA | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:WI|expenditures | expenditures, ESRCV, WI | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:WV|expenditures | expenditures, ESRCV, WV | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:ESRCV:WY|expenditures | expenditures, ESRCV, WY | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:HLRCV:AK|expenditures | expenditures, HLRCV, AK | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:HLRCV:AL|expenditures | expenditures, HLRCV, AL | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:HLRCV:AR|expenditures | expenditures, HLRCV, AR | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:HLRCV:AZ|expenditures | expenditures, HLRCV, AZ | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:HLRCV:CA|expenditures | expenditures, HLRCV, CA | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:HLRCV:CO|expenditures | expenditures, HLRCV, CO | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_residential_annual|eia_seds_res:HLRCV:CT|expenditures | expenditures, HLRCV, CT | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:US|value | value, CLTCB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:US|value | value, ESACB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESCCB:US|value | value, ESCCB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESCCD:US|value | value, ESCCD, US | USD/MMBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESICB:US|value | value, ESICB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESICD:US|value | value, ESICD, US | USD/MMBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESRCB:US|value | value, ESRCB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESRCD:US|value | value, ESRCD, US | USD/MMBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESTCB:US|value | value, ESTCB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESTCD:US|value | value, ESTCD, US | USD/MMBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESTCV:US|value | value, ESTCV, US | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGACB:US|value | value, NGACB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGCCB:US|value | value, NGCCB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGCCD:US|value | value, NGCCD, US | USD/MMBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGEIB:US|value | value, NGEIB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGEID:US|value | value, NGEID, US | USD/MMBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGICB:US|value | value, NGICB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGICD:US|value | value, NGICD, US | USD/MMBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGRCB:US|value | value, NGRCB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGRCD:US|value | value, NGRCD, US | USD/MMBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGTCB:US|value | value, NGTCB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGTCD:US|value | value, NGTCD, US | USD/MMBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NUETB:US|value | value, NUETB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:PATCB:US|value | value, PATCB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:RETCB:US|value | value, RETCB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:TETCB:US|value | value, TETCB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:TETCV:US|value | value, TETCV, US | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:AK|value | value, CLTCB, AK | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:AL|value | value, CLTCB, AL | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:AR|value | value, CLTCB, AR | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:AZ|value | value, CLTCB, AZ | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:CA|value | value, CLTCB, CA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:CO|value | value, CLTCB, CO | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:CT|value | value, CLTCB, CT | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:DC|value | value, CLTCB, DC | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:DE|value | value, CLTCB, DE | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:FL|value | value, CLTCB, FL | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:GA|value | value, CLTCB, GA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:HI|value | value, CLTCB, HI | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:IA|value | value, CLTCB, IA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:ID|value | value, CLTCB, ID | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:IL|value | value, CLTCB, IL | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:IN|value | value, CLTCB, IN | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:KS|value | value, CLTCB, KS | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:KY|value | value, CLTCB, KY | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:LA|value | value, CLTCB, LA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:MA|value | value, CLTCB, MA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:MD|value | value, CLTCB, MD | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:ME|value | value, CLTCB, ME | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:MI|value | value, CLTCB, MI | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:MN|value | value, CLTCB, MN | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:MO|value | value, CLTCB, MO | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:MS|value | value, CLTCB, MS | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:MT|value | value, CLTCB, MT | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:NC|value | value, CLTCB, NC | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:ND|value | value, CLTCB, ND | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:NE|value | value, CLTCB, NE | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:NH|value | value, CLTCB, NH | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:NJ|value | value, CLTCB, NJ | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:NM|value | value, CLTCB, NM | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:NV|value | value, CLTCB, NV | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:NY|value | value, CLTCB, NY | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:OH|value | value, CLTCB, OH | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:OK|value | value, CLTCB, OK | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:OR|value | value, CLTCB, OR | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:PA|value | value, CLTCB, PA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:RI|value | value, CLTCB, RI | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:SC|value | value, CLTCB, SC | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:SD|value | value, CLTCB, SD | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:TN|value | value, CLTCB, TN | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:TX|value | value, CLTCB, TX | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:UT|value | value, CLTCB, UT | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:VA|value | value, CLTCB, VA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:VT|value | value, CLTCB, VT | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:WA|value | value, CLTCB, WA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:WI|value | value, CLTCB, WI | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:WV|value | value, CLTCB, WV | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:WY|value | value, CLTCB, WY | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:AK|value | value, ESACB, AK | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:AL|value | value, ESACB, AL | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:AR|value | value, ESACB, AR | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:AZ|value | value, ESACB, AZ | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:CA|value | value, ESACB, CA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:CO|value | value, ESACB, CO | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:CT|value | value, ESACB, CT | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:DC|value | value, ESACB, DC | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:DE|value | value, ESACB, DE | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:FL|value | value, ESACB, FL | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:GA|value | value, ESACB, GA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:HI|value | value, ESACB, HI | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:IA|value | value, ESACB, IA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:ID|value | value, ESACB, ID | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:IL|value | value, ESACB, IL | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:IN|value | value, ESACB, IN | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:KS|value | value, ESACB, KS | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:KY|value | value, ESACB, KY | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:LA|value | value, ESACB, LA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:MA|value | value, ESACB, MA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:MD|value | value, ESACB, MD | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:ME|value | value, ESACB, ME | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:MI|value | value, ESACB, MI | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:MN|value | value, ESACB, MN | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:MO|value | value, ESACB, MO | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:MS|value | value, ESACB, MS | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:MT|value | value, ESACB, MT | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:NC|value | value, ESACB, NC | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:ND|value | value, ESACB, ND | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:NE|value | value, ESACB, NE | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:NH|value | value, ESACB, NH | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:NJ|value | value, ESACB, NJ | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:NM|value | value, ESACB, NM | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:NV|value | value, ESACB, NV | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:NY|value | value, ESACB, NY | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:OH|value | value, ESACB, OH | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:OK|value | value, ESACB, OK | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:OR|value | value, ESACB, OR | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:PA|value | value, ESACB, PA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:RI|value | value, ESACB, RI | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:SC|value | value, ESACB, SC | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:SD|value | value, ESACB, SD | TBtu | 1990-01-01 to 2024-01-01
erw:eia_primary_energy_monthly|eia:BMPRBUS|production | production, BMPRBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:BMTCBUS|consumption | consumption, BMTCBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:CLPRBUS|production | production, CLPRBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:CLTCBUS|consumption | consumption, CLTCBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:FFPRBUS|production | production, FFPRBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:FFTCBUS|consumption | consumption, FFTCBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:GETCBUS|consumption_production | consumption production, GETCBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:HVTCBUS|consumption_production | consumption production, HVTCBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:NGPRBUS|production | production, NGPRBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:NLPRBUS|production | production, NLPRBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:NNTCBUS|consumption | consumption, NNTCBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:NUETBUS|consumption_production | consumption production, NUETBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:PAPRBUS|production | production, PAPRBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:PMTCBUS|consumption | consumption, PMTCBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:REPRBUS|production | production, REPRBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:RETCBUS|consumption | consumption, RETCBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:SOTCBUS|consumption_production | consumption production, SOTCBUS | TBtu | 1984-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:TEAJBUS|stock_change_and_other | stock change and other, TEAJBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:TEEXBUS|exports | exports, TEEXBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:TEIMBUS|imports | imports, TEIMBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:TENIBUS|net_imports | net imports, TENIBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:TEPRBUS|production | production, TEPRBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:TETCBUS|consumption | consumption, TETCBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:WYTCBUS|consumption_production | consumption production, WYTCBUS | TBtu | 1983-01-01 to 2026-08-01
erw:noaa_uscrn_solar_monthly|uscrn:03047|solar_radiation | solar radiation, 03047 | MJ/m2-day | 2003-06-01 to 2026-09-01
erw:noaa_uscrn_solar_monthly|uscrn:03072|solar_radiation | solar radiation, 03072 | MJ/m2-day | 2007-01-01 to 2026-09-01
erw:noaa_uscrn_solar_monthly|uscrn:04222|solar_radiation | solar radiation, 04222 | MJ/m2-day | 2003-04-01 to 2026-09-01
erw:noaa_uscrn_solar_monthly|uscrn:12987|solar_radiation | solar radiation, 12987 | MJ/m2-day | 2004-03-01 to 2026-06-01
erw:noaa_uscrn_solar_monthly|uscrn:23907|solar_radiation | solar radiation, 23907 | MJ/m2-day | 2008-02-01 to 2026-09-01
erw:noaa_uscrn_solar_monthly|uscrn:53139|solar_radiation | solar radiation, 53139 | MJ/m2-day | 2004-06-01 to 2026-09-01
erw:noaa_uscrn_solar_monthly|uscrn:53151|solar_radiation | solar radiation, 53151 | MJ/m2-day | 2008-05-01 to 2026-09-01
erw:noaa_uscrn_solar_monthly|uscrn:93243|solar_radiation | solar radiation, 93243 | MJ/m2-day | 2004-04-01 to 2026-09-01

Other series of the warehouse near the niche's words:
erw:state_generation_mix_monthly|eia:US|net_generation_solar_mwh | net generation solar mwh, United States | MWh | 2001-01-01 to 2026-09-01
erw:carb_lcfs_credit_prices|carb:lcfs_credit|credit_price_weekly_avg | California's Low Carbon Fuel Standard credit price, the week's volume-weighted average of credit transfers (CARB) | USD/tCO2 | 2019-01-07 to 2026-12-07
erw:carb_lcfs_credit_prices|carb:lcfs_credit|credit_price_type1_weekly_avg | credit price type1 weekly avg, lcfs credit | USD/tCO2 | 2019-10-21 to 2026-12-07
erw:carb_lcfs_credit_prices|carb:lcfs_credit|credit_volume | credit volume, lcfs credit | tCO2 | 2019-10-21 to 2026-12-07
erw:onrr_production_monthly|onrr_production:federal:offshore:gas|production | production, federal, offshore, gas | Mcf | 2003-01-01 to 2026-07-01
erw:onrr_production_monthly|onrr_production:federal:offshore:oil|production | production, federal, offshore, oil | bbl | 2003-01-01 to 2026-07-01
erw:onrr_production_monthly|onrr_production:federal:onshore:coal|production | production, federal, onshore, coal | short_ton | 2003-01-01 to 2026-07-01
erw:onrr_production_monthly|onrr_production:federal:onshore:gas|production | production, federal, onshore, gas | Mcf | 2003-01-01 to 2026-07-01
erw:onrr_production_monthly|onrr_production:federal:onshore:oil|production | production, federal, onshore, oil | bbl | 2003-01-01 to 2026-07-01
erw:eia_capacity_factors_monthly|eia_epa_cf:solar:photovoltaic|capacity_factor | capacity factor, solar, photovoltaic | ratio | 2023-01-01 to 2025-12-01
erw:eia_capacity_factors_monthly|eia_epa_cf:solar:photovoltaic|time_adjusted_capacity | time adjusted capacity, solar, photovoltaic | MW | 2023-01-01 to 2025-12-01
erw:eia_capacity_factors_monthly|eia_epa_cf:solar:thermal|capacity_factor | capacity factor, solar, thermal | ratio | 2023-01-01 to 2025-12-01
erw:eia_capacity_factors_monthly|eia_epa_cf:solar:thermal|time_adjusted_capacity | time adjusted capacity, solar, thermal | MW | 2023-01-01 to 2025-12-01
erw:eia_capacity_factors_annual|eia_epa_cf:solar:photovoltaic|capacity_factor | capacity factor, solar, photovoltaic | ratio | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:solar:photovoltaic|time_adjusted_capacity | time adjusted capacity, solar, photovoltaic | MW | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:solar:thermal|capacity_factor | capacity factor, solar, thermal | ratio | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:solar:thermal|time_adjusted_capacity | time adjusted capacity, solar, thermal | MW | 2015-01-01 to 2025-01-01
erw:interconnection_queue_summary|queue:us:solar|mw_entered | MW of requests entering the interconnection queue in the year, us, solar | MW | 2000-01-01 to 2025-01-01
erw:interconnection_queue_summary|queue:us:solar|requests_entered | requests entering the interconnection queue in the year, us, solar | count | 2000-01-01 to 2025-01-01
erw:state_generation_mix_monthly|eia:AZ|net_generation_solar_mwh | net generation solar mwh, AZ | MWh | 2001-01-01 to 2026-09-01
erw:state_generation_mix_monthly|eia:CA|net_generation_solar_mwh | net generation solar mwh, CA | MWh | 2001-01-01 to 2026-09-01
erw:state_generation_mix_monthly|eia:CO|net_generation_solar_mwh | net generation solar mwh, CO | MWh | 2007-01-01 to 2026-09-01
erw:state_generation_mix_monthly|eia:NV|net_generation_solar_mwh | net generation solar mwh, NV | MWh | 2007-01-01 to 2026-09-01
erw:state_generation_mix_monthly|eia:HI|net_generation_solar_mwh | net generation solar mwh, HI | MWh | 2008-01-01 to 2026-09-01
erw:state_generation_mix_monthly|eia:MA|net_generation_solar_mwh | net generation solar mwh, MA | MWh | 2008-01-01 to 2026-09-01
erw:state_generation_mix_monthly|eia:NC|net_generation_solar_mwh | net generation solar mwh, NC | MWh | 2008-01-01 to 2026-09-01
erw:state_generation_mix_monthly|eia:NJ|net_generation_solar_mwh | net generation solar mwh, NJ | MWh | 2008-01-01 to 2026-09-01
erw:state_generation_mix_monthly|eia:PA|net_generation_solar_mwh | net generation solar mwh, PA | MWh | 2008-01-01 to 2026-09-01
erw:state_generation_mix_monthly|eia:WA|net_generation_solar_mwh | net generation solar mwh, WA | MWh | 2008-01-01 to 2026-09-01
erw:state_generation_mix_monthly|eia:IL|net_generation_solar_mwh | net generation solar mwh, IL | MWh | 2009-01-01 to 2026-09-01
erw:state_generation_mix_monthly|eia:TX|net_generation_solar_mwh | net generation solar mwh, TX | MWh | 2001-01-01 to 2026-09-01
erw:state_generation_mix_monthly|eia:FL|net_generation_solar_mwh | net generation solar mwh, FL | MWh | 2009-10-01 to 2026-09-01
eia:generation:GEO | US net generation, geothermal, all sectors | thousand MWh | annual
eia:generation:SUN | US net generation, solar, all sectors | thousand MWh | annual
eia:generation:WND | US net generation, wind, all sectors | thousand MWh | annual
eia:generation:NUC | US net generation, nuclear, all sectors | thousand MWh | annual
eia:generation:NG | US net generation, natural gas, all sectors | thousand MWh | annual
eia:generation:COL | US net generation, coal, all sectors | thousand MWh | annual
eia:generation:HYC | US net generation, conventional hydroelectric, all sectors | thousand MWh | annual
eia:generation:ALL | US net generation, all fuels, all sectors | thousand MWh | annual
eia:N9010US2 | US natural gas gross withdrawals | million cubic feet | annual
eia:N9040US2 | US natural gas vented and flared | million cubic feet | annual
eia:N9050US2 | US natural gas marketed production | million cubic feet | annual
eia:MCRFPUS2 | US field production of crude oil | thousand barrels per day | annual
eia:N9140US2 | US natural gas total consumption | million cubic feet | annual
eia:mer:GETCBUS | Geothermal energy consumption, US | trillion Btu | annual
eia:mer:SOTCBUS | Solar energy consumption, US | trillion Btu | annual
eia:mer:WYTCBUS | Wind energy consumption, US | trillion Btu | annual
eia:mer:REPRBUS | Total renewable energy production, US | trillion Btu | annual
eia:mer:TETCBUS | Total primary energy consumption, US | trillion Btu | annual
eia:retail-price:IND | US average retail price of electricity, industrial | cents per kWh | annual
eia:retail-sales:COM | US retail sales of electricity, commercial sector | million kWh | annual

What the tables hold:
lbnl_tracking_the_sun: Berkeley Lab, Tracking the Sun, installed distributed solar systems summarised by state, customer segment and year of installation, the 2024 public data file. entity tts:<st>_<segment>; variables systems, systems_priced, systems_battery (count), capacity_dc (MW DC) and price_median (USD/kW: the median of total installed price over DC size, unscreened, not Berkeley Lab's reported figure); freq P1Y; ts_utc 1 January of the year of installation; geo US-<ST>; node and x_segment the customer segment as the file writes it (unknown for its -1).
eia_seds_residential_annual: EIA State Energy Data System, the residential sector: households' energy expenditures by source, their consumption and average price, and each state's population, a year. entity eia_seds_res:<seriesId>:<state>; variable expenditures (USD), consumption (TBtu), price (USD/MMBtu) or population (count); ts_utc the year's 1 January; freq P1Y; geo US-<state> or US; node the series' name; x_series; x_source. Series: TERCV, ESRCV, NGRCV, PARCV, DFRCV, HLRCV, KSRCV, WDRCV, TERCB, TERCD, TPOPP. Million dollars as USD, billion Btu as TBtu, thousands as a count.
eia_seds_state_energy: EIA State Energy Data System, each state's consumption by source, electricity prices by sector and expenditures, a year. entity eia_seds:<seriesId>:<state>; variable value; ts_utc the year's 1 January; freq P1Y; node the series' name. Series: TETCB, ESTCB, NGTCB, CLTCB, PATCB, RETCB, NUETB, ESRCD, ESCCD, ESICD, ESTCD, ESTCV, TETCV, ESRCB, ESCCB, ESICB, ESACB, NGRCB, NGCCB, NGICB, NGEIB, NGACB, NGRCD, NGCCD, NGICD, NGEID, NGTCD. Billion Btu as TBtu, dollars per million Btu as USD/MMBtu, million dollars as USD.
eia_primary_energy_monthly: EIA Monthly Energy Review: U.S. primary energy production, imports, exports and consumption, in all and by source, monthly, TBtu. freq P1M: ts_utc is the date EIA reports at 00:00:00Z (weekly: week-ending date; monthly: first of the month).
noaa_uscrn_solar_monthly: NOAA, U.S. Climate Reference Network (USCRN) monthly01, the month's average daily total global solar radiation at 8 stations near CAISO's and ERCOT's solar fleets, 2003-04 to 2026-09. entity uscrn:<WBAN>; variable solar_radiation (MJ/m2-day: MJ per square meter a day, NOAA's SOLRAD_MONTHLY_AVG); freq P1M; ts_utc the month's first day (NOAA's months are local standard time); geo US-<state>; ba ciso or erco; node the station; x_station, x_lat, x_lon (WGS-84), x_logger (the datalogger program's version).

## Schema of the answer

```json
{
 "type": "object",
 "properties": {
  "question": {
   "type": "string"
  },
  "names": {
   "type": "array",
   "items": {
    "type": "string"
   }
  },
  "definition": {
   "type": "string"
  },
  "out_of_scope": {
   "type": "array",
   "items": {
    "type": "string"
   }
  },
  "parts": {
   "type": "array",
   "items": {
    "type": "object",
    "properties": {
     "name": {
      "type": "string"
     },
     "who": {
      "type": "string"
     }
    },
    "required": [
     "name",
     "who"
    ],
    "additionalProperties": false
   }
  },
  "series": {
   "type": "array",
   "items": {
    "type": "object",
    "properties": {
     "id": {
      "type": "string"
     },
     "title": {
      "type": "string"
     },
     "measure": {
      "type": "string"
     },
     "what": {
      "type": "string"
     }
    },
    "required": [
     "id",
     "title",
     "measure",
     "what"
    ],
    "additionalProperties": false
   }
  },
  "near": {
   "type": "array",
   "items": {
    "type": "object",
    "properties": {
     "id": {
      "type": "string"
     },
     "what": {
      "type": "string"
     }
    },
    "required": [
     "id",
     "what"
    ],
    "additionalProperties": false
   }
  },
  "companies_to_find": {
   "type": "array",
   "items": {
    "type": "string"
   }
  },
  "events_to_find": {
   "type": "array",
   "items": {
    "type": "string"
   }
  },
  "where_to_look": {
   "type": "array",
   "items": {
    "type": "string"
   }
  }
 },
 "required": [
  "question",
  "names",
  "definition",
  "out_of_scope",
  "parts",
  "series",
  "near",
  "companies_to_find",
  "events_to_find",
  "where_to_look"
 ],
 "additionalProperties": false
}
```
