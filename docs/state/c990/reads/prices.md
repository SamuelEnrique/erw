# A fresh reader on `/prices` (chain 990, 22 December 2026)

A subagent's own words, from four pictures of the local build and the page's text. Not checked: a reader can misread.

**First screen, written before I opened the rest:** newest wholesale power prices by hub and zone for six grid operators, for traders, developers or analysts. A hub can be clicked for its last 30 days. It opens with license and table-name text, and the day-ahead column is full of "no data".

1. **Thirty seconds:** clear enough after the title and the paragraph, but the first thing under "Power prices" is fine print about licenses, not the point of the page.
2. **Takeaway:** ERCOT HB_HUBAVG is 17.13 USD/MWh real time, and SPP South is -16.54. I would half trust them: interval and source are stated, but times are UTC only and every day-ahead value is missing.
3. **Lost the thread:** "Tables read, with their licenses: iso_rtm_hub_prices held for MISO: license needed; ..." I could not tell whether I was locked out. Also "main" after a hub name is unexplained.
4. **Empty or broken:** every ERCOT, CAISO and SPP row says "no data: this hour is not in iso_dam_hub_prices; its newest hour held is 2026-12-22 05:00 UTC" (07:00 for CAISO), and "Hour start (UTC)" is blank throughout.
4. (cont.) NYISO, MISO and ISO-NE are only "license needed", so "six ISOs" delivers three. "Download the tables:" lists only "held: license needed", with nothing to download.
5. **Insider or machine text:** "Supabase table latest_prices (warehouse/connectors/latest_prices.py, every 15 minutes)".
5. (cont.) "source report caiso:PRC_LMP;ercot:NP4-190-CD;miso:da_expost_lmp;spp:DA-LMP-SL", repeated under unrelated grids.
5. (cont.) "Decisions on this page (each with its default and its source on hover)", and codes such as "TH_ZP26_GEN-APND" and ".H.INTERNAL_HUB" with no plain name.
6. **Phone:** tables need sideways scrolling. The day-ahead column is off screen and its message is cut at "no data: thi". MISO and ISO-NE cut "license needed" and their headers.
6. (cont.) The "(15-minute settlement point price)" note wraps to six or seven lines and makes rows very tall. The footnotes are very small, and the menu wraps to three rows.
7. **Stay or send:** no. Half of what it promises reads "no data" or "license needed", and it looks like a debugging view.
8. **Single most helpful change:** make one compact table of plain hub names with real-time price, day-ahead price and local time. Show the latest day-ahead hour held instead of an error sentence, and move the license, table and source text into one note at the bottom.
