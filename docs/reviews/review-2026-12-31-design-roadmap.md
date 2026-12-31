# The design roadmap: what the sitting of 31 December needs

Energy Research Warehouse (ERW), chain 1014, sessions 34200 to 34204, portable-laptop, 31 December 2026. For Samuel and Claude, to set the roadmap of the build of 1 to 3 January. It builds nothing and lands nothing. Model spend USD 0.

## The answers, in one screen

1. **The count.** The pages are as crowded as he says, and the new designs are more crowded than the pages they replace: the new front page holds 2,553 words against the old home page's 578, with 322 on the first screen and 815 in its sources block. The median working page shows 1,180 words.
2. **News.** There is no current news to reuse: nothing has been scored since 12 November and outlets' headlines are under a license hold. What is fresh and good-looking is the warehouse's own: the daily chart (to 30 December), 14 approved findings, 16 more that wait for his yes.
3. **The grid.** The design is an article about one week, not the tool. Of the tool's 26 routes it draws 4, links to none and leaves 20 unreachable.
4. **The tools.** He is right. The eight motion skills were read once and applied to no page. Of the visual skills only two ran, as checkers after the drawing. And the rules forbade motion: "No motion" in the brand, "Motion only where it is the data" in the spec of 24 December.
5. **Ten sites.** On all ten one visual owns the first screen and the words are a few dozen. Sources are never a section.
6. **Proposals.** Three home pages that differ in kind (the map as the page, the news as the page, the tools as the page); six tabs with sub-tabs in place of ten links; a word budget by page type held by a test, and every source behind its citation.
7. **The build.** Three days finish the home page, the menu, the citation card and about fifteen pages cut to budget. Not the whole site's text, not outlets' news, not the reports.

**What needs his word on 31 December** is listed at the head of section 7: six decisions.

## 1. The count

**The answer.** Samuel is right, and the new designs made it worse, not better. The median working page shows 1,180 words and puts 263 of them on the first screen of a laptop. Each new design holds more words than the page it would replace:

| The page | Main today | The new design | Its sources block |
|---|---|---|---|
| Home | `/`: 578 words | `/design/front`: 2,553 words, 322 on the first screen | 815 words |
| The grid | `/grid`: 850 | `/design/grid`: 2,824, 399 on the first screen | 726 |
| The price board | `/board`: 1,642 | `/design/board`: 3,281, and 357 controls | 993 |
| Thesis Builder | `/thesis`: 1,595 | `/thesis/paper`: 3,681 | 209 |
| A tool in the frame | `/cost-of-power`: 2,522 | `/design/look/datacenters`: 2,592, 66 controls | 901 |

Five more facts from the table:

- **Words.** Of 124 working pages (main, the new designs and the frame, without the reference pages under `/data`, `/terms` and `/privacy`), 111 hold over 300 words, 68 over 1,000 and 35 over 2,000.
- **First screen.** 121 of the 124 show more than 70 words on the first screen at 1440. All 124 show more than 40 at 390. The sites of section 5 keep the words around their first visual to a few dozen.
- **Sources and methods.** 106 of the 124 carry such a block. Together the blocks hold 72,880 words, against 196,772 words a reader sees on those pages with nothing opened: more than a third as much again, most of it in folds at the foot.
- **Controls.** 13 working pages hold more than 50 controls. `/policy` holds 416, the new board 357, `/research` 162.
- **Motion.** No working page had one CSS or browser animation running when read. Nine of chain 985's drafts did. The map's dots on the front and grid designs are drawn by script on a canvas and are the only motion.

**How it was counted.** Session 34200, 31 December 2026, 06:22 to 06:43 UTC, from the live site through the internal view, in headless Chrome at 1440 by 900 and 390 by 844, each page scrolled once to its foot and back (`runs/c1014/count.mjs`, kept outside git). 285 addresses were asked: every page of `site/app` with no parameter, every line of the release list, the fifteen framed tool pages, and one example of each page with a parameter. 272 different pages were read; 11 addresses redirect to a page already counted; `/reports` is not a page; `/companies/rows` did not load.

- **Words** are the words a reader sees with nothing opened, the menu bar and foot included (a closed menu or fold adds nothing).
- **First screen** is the words inside the first window before any scroll, at each width. The head's own words are in it: 30 to 150 at 1440 on main, where the menu and the grid tabs stand, about 37 on the new head.
- **Charts** are drawings, canvases and pictures at least 160 by 90 pixels.
- **Controls** are buttons, selects, inputs, tabs, sliders and folds outside the head and foot. Links are not counted.
- **Sources and methods words** are every word, closed folds included, under a heading such as "Sources and methods", "Tables and fine print", "Tables and licenses", "Decisions on this page", "what each figure counts", "A confession", "Faults in our sources", "Method", "Notes", or in a line that begins "Source:". So this column can pass the Words column on a page that folds its sources away (`/datacenters`: 1,666 against 1,682).
- **Limits.** A tabbed page is counted as it opens, on its first tab: a thesis report or `/storage` holds more behind its tabs. A draft of chain 985 is one screen by design, which is why its counts are small. The sources rule is by heading, so a methods paragraph under an unlisted heading is missed and the true figure is higher.

**By kind of page:**

| Kind | Pages | Median words | Most words | Median first screen, 1440 | Median first screen, 390 | Median charts | Median controls | Median sources words | Pages with a sources block | Median screens tall |
|---|---|---|---|---|---|---|---|---|---|---|
| main | 118 | 1,195 | 117,934 | 268 | 135 | 1 | 8 | 438 | 93 | 4.3 |
| new design | 5 | 2,824 | 3,681 | 305 | 128 | 9 | 16 | 726 | 5 | 6.5 |
| new frame | 15 | 1,267 | 4,723 | 274 | 124 | 1 | 27 | 736 | 13 | 4.6 |
| draft (chain 985) | 134 | 235 | 774 | 179 | 83 | 0 | 3 | 0 | 2 | 1.2 |

**Every page, most words first** (272 rows; "from" names the address asked where it redirects):

| # | Page | Kind | Words | First screen, 1440 | First screen, 390 | Charts | Controls | Sources and methods words | Screens tall, 1440 / 390 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `/data/licenses` | main | 117,934 | 286 | 265 | 0 | 0 | 9 | 426.5 / 695.1 |
| 2 | `/data/methods/generator_earns_algorithm` | main | 27,769 | 371 | 179 | 0 | 0 | 110 | 63.9 / 136.3 |
| 3 | `/data/methods/battery_earns_algorithm` | main | 24,343 | 398 | 180 | 0 | 0 | 0 | 55.9 / 115.4 |
| 4 | `/data/methods/grid_network` | main | 19,940 | 231 | 105 | 0 | 0 | 0 | 49.9 / 93.5 |
| 5 | `/data/methods/datacenter_pays_algorithm` | main | 16,938 | 409 | 183 | 0 | 0 | 0 | 41.5 / 81.3 |
| 6 | `/data/standard` | main | 11,845 | 285 | 181 | 0 | 0 | 0 | 30.0 / 58.3 |
| 7 | `/data/methods/battery_stack` | main | 10,185 | 258 | 156 | 0 | 0 | 0 | 27.9 / 56.8 |
| 8 | `/data/faults` | main | 8,571 | 334 | 220 | 0 | 0 | 20 | 21.8 / 36.3 |
| 9 | `/policy` | main | 7,639 | 583 | 164 | 2 | 416 | 64 | 25.6 / 49.7 |
| 10 | `/equities` | main | 6,978 | 142 | 71 | 2 | 17 | 16 | 34.8 / 40.2 |
| 11 | `/contracts` | main | 6,570 | 343 | 204 | 0 | 4 | 1,434 | 32.1 / 36.4 |
| 12 | `/design/look/research` | new frame | 4,723 | 122 | 83 | 21 | 162 | 1,840 | 17.0 / 25.5 |
| 13 | `/research` (from `/analysis`) | main | 4,659 | 87 | 62 | 21 | 162 | 1,840 | 16.0 / 23.2 |
| 14 | `/supply` | main | 4,407 | 361 | 145 | 14 | 38 | 807 | 11.1 / 17.3 |
| 15 | `/forecast` | main | 4,254 | 178 | 81 | 6 | 30 | 36 | 14.4 / 23.5 |
| 16 | `/data/methods/cost_of_power` | main | 3,998 | 283 | 187 | 0 | 0 | 0 | 12.2 / 21.0 |
| 17 | `/cost-of-power/battery/awards` | main | 3,799 | 354 | 160 | 1 | 8 | 1,475 | 9.3 / 14.4 |
| 18 | `/design/look/generators` | new frame | 3,762 | 327 | 154 | 2 | 74 | 1,180 | 9.7 / 15.6 |
| 19 | `/data/methods/storage` | main | 3,742 | 176 | 111 | 0 | 0 | 0 | 12.0 / 20.9 |
| 20 | `/cost-of-power/seller` (from `/cost-of-power/seller/v2`) | main | 3,686 | 301 | 121 | 2 | 74 | 1,180 | 9.4 / 16.6 |
| 21 | `/thesis?look=paper` (from `/thesis/paper`) | new design | 3,681 | 246 | 123 | 5 | 7 | 209 | 7.9 / 16.7 |
| 22 | `/design/look/batteries` | new frame | 3,550 | 371 | 144 | 1 | 73 | 798 | 8.7 / 13.9 |
| 23 | `/cost-of-power/battery` | main | 3,477 | 334 | 124 | 1 | 73 | 798 | 8.4 / 14.9 |
| 24 | `/reports/draft/ai-gigawatts` | main | 3,311 | 476 | 260 | 4 | 0 | 90 | 8.3 / 11.8 |
| 25 | `/design/board` | new design | 3,281 | 300 | 130 | 11 | 357 | 993 | 9.6 / 22.2 |
| 26 | `/grid?grid=caiso` (from `/grid/caiso`) | main | 3,179 | 298 | 69 | 3 | 37 | 717 | 12.4 / 18.6 |
| 27 | `/design/grid` | new design | 2,824 | 399 | 128 | 19 | 34 | 726 | 6.5 / 16.1 |
| 28 | `/grid/caiso/alerts` | main | 2,763 | 398 | 190 | 40 | 2 | 978 | 8.6 / 19.1 |
| 29 | `/design/look/datacenters` | new frame | 2,592 | 171 | 114 | 1 | 66 | 901 | 8.9 / 14.9 |
| 30 | `/design/look/curtailment` | new frame | 2,578 | 407 | 146 | 8 | 19 | 817 | 12.5 / 17.3 |
| 31 | `/design/front` | new design | 2,553 | 322 | 112 | 9 | 16 | 815 | 5.3 / 14.0 |
| 32 | `/curtailment` (from `/curtailment/v2`) | main | 2,539 | 372 | 176 | 8 | 19 | 817 | 12.0 / 17.7 |
| 33 | `/events/elliott-2022` | main | 2,529 | 379 | 255 | 16 | 36 | 1,246 | 8.7 / 14.4 |
| 34 | `/cost-of-power` | main | 2,522 | 150 | 78 | 1 | 66 | 901 | 8.6 / 14.8 |
| 35 | `/events/cold-2026` | main | 2,409 | 383 | 249 | 14 | 31 | 1,317 | 9.0 / 13.6 |
| 36 | `/events/cold-2025` | main | 2,382 | 357 | 224 | 14 | 31 | 1,317 | 9.0 / 13.6 |
| 37 | `/grid?grid=ercot` (from `/grid/ercot`) | main | 2,267 | 242 | 75 | 5 | 39 | 752 | 10.5 / 15.6 |
| 38 | `/events/covid-2020` | main | 2,185 | 316 | 200 | 14 | 31 | 1,363 | 8.3 / 12.7 |
| 39 | `/congestion` | main | 2,119 | 255 | 91 | 3 | 14 | 782 | 7.6 / 11.0 |
| 40 | `/grid?grid=spp` (from `/grid/spp`) | main | 2,113 | 233 | 92 | 5 | 38 | 747 | 10.5 / 15.2 |
| 41 | `/severance` | main | 2,091 | 394 | 233 | 0 | 13 | 1,305 | 3.4 / 7.5 |
| 42 | `/design/look/home-battery` | new frame | 2,088 | 199 | 141 | 0 | 5 | 134 | 4.6 / 7.8 |
| 43 | `/grid?grid=pjm` (from `/grid/pjm`) | main | 2,033 | 212 | 91 | 5 | 35 | 656 | 9.9 / 14.4 |
| 44 | `/events/caiso-heat-2020` | main | 2,011 | 399 | 236 | 7 | 18 | 1,217 | 7.1 / 9.6 |
| 45 | `/play/battery` | main | 2,003 | 317 | 139 | 0 | 5 | 134 | 4.3 / 6.8 |
| 46 | `/events/ercot-heat-2023` | main | 1,997 | 361 | 240 | 8 | 20 | 1,228 | 7.7 / 10.1 |
| 47 | `/prices/compare` | main | 1,954 | 317 | 161 | 1 | 6 | 921 | 5.5 / 9.2 |
| 48 | `/events/east-heat-2025` | main | 1,952 | 319 | 200 | 10 | 23 | 1,215 | 7.4 / 10.8 |
| 49 | `/grid?grid=nyiso` (from `/grid/nyiso`) | main | 1,950 | 222 | 75 | 5 | 35 | 659 | 9.7 / 14.1 |
| 50 | `/grid?grid=miso` (from `/grid/miso`) | main | 1,941 | 199 | 74 | 5 | 34 | 681 | 9.9 / 14.2 |
| 51 | `/grid?grid=isone` (from `/grid/isone`) | main | 1,940 | 225 | 73 | 5 | 36 | 693 | 9.8 / 14.2 |
| 52 | `/events/uri-2021` | main | 1,933 | 337 | 217 | 8 | 21 | 1,257 | 7.5 / 9.7 |
| 53 | `/events/caiso-heat-2022` | main | 1,885 | 282 | 145 | 7 | 17 | 1,198 | 7.4 / 9.8 |
| 54 | `/thesis/next-generation-geothermal` | main | 1,808 | 278 | 128 | 1 | 24 | 2,051 | 4.3 / 9.6 |
| 55 | `/ai-energy` | main | 1,786 | 304 | 125 | 0 | 4 | 360 | 4.6 / 5.8 |
| 56 | `/reports/draft/shape-premium` | main | 1,767 | 363 | 218 | 5 | 0 | 39 | 5.2 / 7.8 |
| 57 | `/design/look/prices` | new frame | 1,721 | 392 | 116 | 0 | 78 | 918 | 4.3 / 8.9 |
| 58 | `/datacenters` | main | 1,682 | 287 | 168 | 1 | 10 | 1,666 | 6.9 / 8.5 |
| 59 | `/board` | main | 1,642 | 488 | 129 | 1 | 78 | 918 | 4.3 / 8.8 |
| 60 | `/attention` | main | 1,620 | 185 | 129 | 3 | 31 | 59 | 5.4 / 9.7 |
| 61 | `/thesis/on-site-power-for-ai-datacenters` | main | 1,620 | 429 | 141 | 0 | 21 | 457 | 4.1 / 8.9 |
| 62 | `/thesis` | main | 1,595 | 314 | 88 | 0 | 5 | 0 | 1.9 / 3.3 |
| 63 | `/industry` | main | 1,573 | 155 | 113 | 4 | 27 | 544 | 8.9 / 11.6 |
| 64 | `/states` | main | 1,478 | 170 | 92 | 6 | 22 | 791 | 8.6 / 11.7 |
| 65 | `/thesis/paper/us-lng-export-terminals` | new design | 1,456 | 305 | 152 | 1 | 11 | 584 | 3.7 / 7.6 |
| 66 | `/grid?view=clean` (from `/emissions`) | main | 1,390 | 362 | 151 | 4 | 21 | 507 | 5.6 / 8.0 |
| 67 | `/queues/places` | main | 1,339 | 171 | 111 | 1 | 6 | 192 | 5.5 / 7.3 |
| 68 | `/shoulder` | main | 1,324 | 399 | 176 | 2 | 3 | 1,236 | 4.3 / 6.6 |
| 69 | `/learn/problems` | main | 1,308 | 483 | 231 | 0 | 2 | 1,870 | 2.2 / 4.9 |
| 70 | `/design/look/queue` | new frame | 1,267 | 367 | 165 | 3 | 4 | 736 | 5.0 / 6.9 |
| 71 | `/storage/places` | main | 1,203 | 187 | 107 | 1 | 6 | 253 | 5.7 / 7.6 |
| 72 | `/grid?view=mix&mix=stress` (from `/mix/stress`) | main | 1,195 | 206 | 71 | 2 | 22 | 438 | 5.3 / 7.8 |
| 73 | `/queues` | main | 1,180 | 325 | 146 | 3 | 4 | 736 | 4.7 / 6.9 |
| 74 | `/thesis/us-lng-export-terminals` | main | 1,163 | 330 | 134 | 0 | 8 | 104 | 3.0 / 6.1 |
| 75 | `/design/look/storage` | new frame | 1,153 | 159 | 124 | 4 | 7 | 560 | 4.6 / 6.6 |
| 76 | `/learn/bill` | main | 1,117 | 485 | 231 | 0 | 30 | 1,248 | 2.8 / 5.5 |
| 77 | `/demand?view=consumption` (from `/consumption`) | main | 1,115 | 233 | 138 | 0 | 0 | 208 | 3.8 / 5.3 |
| 78 | `/privacy` | main | 1,091 | 463 | 268 | 0 | 0 | 0 | 2.5 / 3.8 |
| 79 | `/explore/interconnection` | main | 1,087 | 277 | 135 | 3 | 17 | 1,216 | 4.5 / 6.3 |
| 80 | `/storage` | main | 1,068 | 161 | 107 | 4 | 7 | 560 | 4.0 / 5.6 |
| 81 | `/design/look/grid` | new frame | 943 | 213 | 85 | 3 | 27 | 438 | 5.2 / 8.5 |
| 82 | `/explore/ercot-peak-premium` | main | 934 | 221 | 144 | 3 | 17 | 1,157 | 4.5 / 6.6 |
| 83 | `/design/look/companies` | new frame | 922 | 301 | 141 | 0 | 14 | 77 | 3.0 / 3.9 |
| 84 | `/impact` | main | 919 | 270 | 85 | 4 | 68 | 0 | 3.8 / 6.5 |
| 85 | `/terms` | main | 890 | 328 | 182 | 0 | 1 | 0 | 2.5 / 3.7 |
| 86 | `/storage?tab=owners` (from `/storage/owners`) | main | 859 | 225 | 108 | 1 | 3 | 562 | 3.9 / 5.5 |
| 87 | `/grid?view=mix` (from `/mix`) | main | 850 | 206 | 71 | 3 | 27 | 438 | 4.8 / 7.7 |
| 88 | `/grid` | main | 850 | 206 | 71 | 3 | 27 | 438 | 4.8 / 7.7 |
| 89 | `/companies` | main | 840 | 263 | 62 | 0 | 14 | 77 | 3.2 / 4.6 |
| 90 | `/roundup` | main | 836 | 338 | 136 | 1 | 2 | 227 | 3.5 / 5.4 |
| 91 | `/demand` | main | 828 | 347 | 145 | 4 | 1 | 629 | 3.6 / 5.3 |
| 92 | `/explore/demand-growth` | main | 823 | 225 | 145 | 3 | 8 | 1,365 | 4.4 / 5.3 |
| 93 | `/design/look/map` | new frame | 804 | 239 | 155 | 5 | 26 | 831 | 3.9 / 5.1 |
| 94 | `/grid?view=mix&mix=day` (from `/mix/v2`) | main | 796 | 206 | 71 | 2 | 22 | 438 | 4.3 / 6.7 |
| 95 | `/research/card/batteries_lunch` | main | 793 | 245 | 94 | 1 | 5 | 35 | 2.1 / 3.5 |
| 96 | `/design/less-a` | draft (chain 985) | 774 | 684 | 125 | 0 | 2 | 0 | 1.4 / 2.9 |
| 97 | `/battery/customer` | main | 763 | 428 | 188 | 0 | 21 | 1,101 | 2.9 / 4.8 |
| 98 | `/about` | main | 751 | 254 | 135 | 0 | 22 | 22 | 2.8 / 4.7 |
| 99 | `/roundup/2026-W45` | main | 735 | 237 | 126 | 1 | 2 | 227 | 3.5 / 4.9 |
| 100 | `/tour` | main | 728 | 302 | 212 | 0 | 0 | 0 | 2.3 / 3.2 |
| 101 | `/conditions` | main | 725 | 185 | 149 | 6 | 18 | 626 | 4.3 / 5.4 |
| 102 | `/severance?tab=lease` (from `/severance/lease`) | main | 720 | 441 | 247 | 0 | 7 | 1,287 | 1.8 / 3.3 |
| 103 | `/map` (from `/map/v2`) | main | 717 | 263 | 128 | 5 | 26 | 831 | 3.4 / 5.2 |
| 104 | `/home/v2` | main | 711 | 430 | 119 | 0 | 0 | 0 | 1.7 / 4.2 |
| 105 | `/storage?tab=buildout` (from `/storage/buildout`) | main | 704 | 257 | 108 | 2 | 5 | 552 | 3.1 / 4.6 |
| 106 | `/demand?view=weather` (from `/demand/weather`) | main | 703 | 226 | 151 | 1 | 4 | 48 | 3.3 / 4.4 |
| 107 | `/design/research-b` | draft (chain 985) | 688 | 144 | 80 | 1 | 2 | 38 | 2.4 / 5.0 |
| 108 | `/prices` | main | 650 | 308 | 131 | 0 | 2 | 709 | 2.4 / 4.7 |
| 109 | `/data` | main | 628 | 268 | 152 | 0 | 8 | 64 | 2.6 / 3.7 |
| 110 | `/learn/problems/know-your-grid` | main | 582 | 361 | 232 | 0 | 6 | 333 | 2.3 / 3.2 |
| 111 | `/` | main | 578 | 206 | 94 | 1 | 0 | 76 | 2.1 / 4.0 |
| 112 | `/design/home-b` | draft (chain 985) | 569 | 182 | 76 | 0 | 32 | 0 | 2.3 / 4.3 |
| 113 | `/design/shut-b` | draft (chain 985) | 552 | 459 | 151 | 0 | 2 | 0 | 1.4 / 2.7 |
| 114 | `/digest/2026-11-12` | main | 543 | 251 | 134 | 1 | 2 | 167 | 2.6 / 3.7 |
| 115 | `/curtailment/where-when` | main | 538 | 162 | 108 | 1 | 8 | 502 | 2.9 / 3.7 |
| 116 | `/events` | main | 536 | 375 | 151 | 0 | 1 | 1,222 | 1.6 / 3.3 |
| 117 | `/subscribe` | main | 535 | 299 | 251 | 0 | 14 | 0 | 1.4 / 2.3 |
| 118 | `/grid?grid=us48&view=network` (from `/network`) | main | 530 | 286 | 125 | 1 | 30 | 294 | 2.9 / 4.5 |
| 119 | `/prices?tab=ercot` (from `/explorer/ercot-peak-premium`) | main | 529 | 192 | 137 | 3 | 9 | 119 | 2.9 / 3.8 |
| 120 | `/research/card/siting_flexible` | main | 528 | 258 | 112 | 1 | 5 | 24 | 1.6 / 2.4 |
| 121 | `/design/home-a` | draft (chain 985) | 523 | 208 | 102 | 2 | 17 | 0 | 2.1 / 3.6 |
| 122 | `/design/thesis-a` | draft (chain 985) | 513 | 234 | 88 | 1 | 7 | 0 | 2.0 / 4.3 |
| 123 | `/design/thesis-b` | draft (chain 985) | 502 | 151 | 71 | 2 | 3 | 0 | 2.1 / 4.1 |
| 124 | `/map?tab=resources` (from `/resources`) | main | 499 | 163 | 145 | 1 | 33 | 730 | 3.2 / 3.6 |
| 125 | `/design/thesis-c` | draft (chain 985) | 491 | 191 | 95 | 1 | 11 | 0 | 1.9 / 3.6 |
| 126 | `/design/home-c` | draft (chain 985) | 490 | 215 | 92 | 1 | 3 | 0 | 1.7 / 3.9 |
| 127 | `/design/fault-b` | draft (chain 985) | 481 | 290 | 142 | 0 | 2 | 0 | 1.7 / 2.7 |
| 128 | `/start` | main | 473 | 248 | 95 | 1 | 6 | 74 | 2.4 / 3.7 |
| 129 | `/research/card/siting_gigawatt` | main | 459 | 239 | 104 | 1 | 5 | 31 | 1.5 / 2.3 |
| 130 | `/research/2026-W49` | main | 446 | 264 | 79 | 1 | 3 | 128 | 1.4 / 2.2 |
| 131 | `/design/ask-a` | draft (chain 985) | 429 | 240 | 100 | 0 | 9 | 0 | 1.4 / 3.2 |
| 132 | `/design/board-a` | draft (chain 985) | 413 | 196 | 119 | 0 | 2 | 0 | 1.7 / 2.7 |
| 133 | `/design/look/ev` | new frame | 395 | 232 | 114 | 1 | 30 | 0 | 2.0 / 3.6 |
| 134 | `/design/research-a` | draft (chain 985) | 368 | 232 | 93 | 1 | 1 | 38 | 1.8 / 3.0 |
| 135 | `/design/look/policy` | new frame | 368 | 274 | 120 | 0 | 39 | 35 | 1.5 / 2.7 |
| 136 | `/design/look/ask` | new frame | 365 | 281 | 76 | 0 | 9 | 0 | 1.4 / 2.7 |
| 137 | `/design/tabl-a` | draft (chain 985) | 356 | 284 | 144 | 0 | 2 | 0 | 1.3 / 2.0 |
| 138 | `/prices/ercot%3AHB_BUSAVG` | main | 345 | 282 | 135 | 1 | 4 | 34 | 1.2 / 2.0 |
| 139 | `/design/gen-b` | draft (chain 985) | 315 | 234 | 107 | 0 | 2 | 0 | 1.3 / 1.9 |
| 140 | `/design/policy-b` | draft (chain 985) | 312 | 172 | 70 | 0 | 7 | 0 | 1.4 / 2.1 |
| 141 | `/design/about-a` | draft (chain 985) | 311 | 230 | 112 | 0 | 4 | 0 | 1.2 / 2.0 |
| 142 | `/design/bat-b` | draft (chain 985) | 308 | 198 | 83 | 0 | 7 | 0 | 1.5 / 2.2 |
| 143 | `/design/outq-a` | draft (chain 985) | 307 | 259 | 96 | 0 | 2 | 0 | 1.3 / 2.2 |
| 144 | `/play/ev` | main | 307 | 229 | 134 | 1 | 30 | 0 | 1.6 / 2.9 |
| 145 | `/design/ask-b` | draft (chain 985) | 302 | 156 | 79 | 0 | 12 | 0 | 1.5 / 2.6 |
| 146 | `/design/pset-b` | draft (chain 985) | 301 | 206 | 146 | 0 | 2 | 0 | 1.4 / 2.2 |
| 147 | `/design/bat-a` | draft (chain 985) | 300 | 222 | 100 | 0 | 7 | 0 | 1.2 / 2.0 |
| 148 | `/design/stpol-a` | draft (chain 985) | 298 | 195 | 98 | 0 | 54 | 0 | 1.4 / 2.0 |
| 149 | `/design/board-b` | draft (chain 985) | 298 | 192 | 85 | 0 | 2 | 0 | 1.4 / 1.9 |
| 150 | `/design/sales-b` | draft (chain 985) | 296 | 237 | 109 | 0 | 54 | 0 | 1.3 / 2.0 |
| 151 | `/design/jam-b` | draft (chain 985) | 294 | 190 | 93 | 0 | 2 | 0 | 1.4 / 2.2 |
| 152 | `/design/state-b` | draft (chain 985) | 294 | 239 | 109 | 0 | 54 | 0 | 1.3 / 2.0 |
| 153 | `/design/ev-a` | draft (chain 985) | 293 | 227 | 123 | 0 | 4 | 0 | 1.2 / 1.8 |
| 154 | `/design/stpol-b` | draft (chain 985) | 293 | 241 | 95 | 0 | 3 | 0 | 1.3 / 2.2 |
| 155 | `/design/evts-a` | draft (chain 985) | 292 | 247 | 88 | 0 | 11 | 0 | 1.3 / 2.2 |
| 156 | `/design/policy-a` | draft (chain 985) | 285 | 215 | 63 | 0 | 4 | 0 | 1.3 / 2.1 |
| 157 | `/design/grid-b` | draft (chain 985) | 285 | 196 | 92 | 0 | 2 | 0 | 1.3 / 2.2 |
| 158 | `/design/clean-a` | draft (chain 985) | 284 | 225 | 71 | 0 | 2 | 0 | 1.2 / 2.1 |
| 159 | `/ask` | main | 283 | 257 | 102 | 0 | 9 | 0 | 1.0 / 2.0 |
| 160 | `/design/fault-a` | draft (chain 985) | 282 | 239 | 63 | 0 | 3 | 0 | 1.2 / 2.5 |
| 161 | `/design/waste-b` | draft (chain 985) | 282 | 201 | 93 | 0 | 4 | 0 | 1.3 / 1.8 |
| 162 | `/deals` | main | 278 | 252 | 212 | 0 | 2 | 1,046 | 1.1 / 1.5 |
| 163 | `/design/about-b` | draft (chain 985) | 275 | 188 | 85 | 1 | 2 | 0 | 1.3 / 2.0 |
| 164 | `/design/gen-a` | draft (chain 985) | 271 | 190 | 94 | 0 | 7 | 0 | 1.2 / 1.7 |
| 165 | `/design/supply-b` | draft (chain 985) | 271 | 221 | 80 | 0 | 2 | 0 | 1.2 / 2.0 |
| 166 | `/deals?tab=tracker` (from `/deals/v2`) | main | 269 | 238 | 186 | 0 | 2 | 1,088 | 1.2 / 1.6 |
| 167 | `/design/cheap-b` | draft (chain 985) | 268 | 216 | 89 | 0 | 3 | 0 | 1.3 / 2.5 |
| 168 | `/design/ev-b` | draft (chain 985) | 268 | 207 | 84 | 1 | 3 | 0 | 1.3 / 2.0 |
| 169 | `/design/big-b` | draft (chain 985) | 265 | 199 | 77 | 0 | 2 | 0 | 1.4 / 2.1 |
| 170 | `/design/jam-a` | draft (chain 985) | 265 | 211 | 102 | 0 | 2 | 0 | 1.2 / 2.1 |
| 171 | `/demos` | main | 264 | 238 | 79 | 3 | 0 | 0 | 1.0 / 2.9 |
| 172 | `/design/clean-b` | draft (chain 985) | 262 | 203 | 108 | 0 | 3 | 0 | 1.2 / 1.9 |
| 173 | `/design/dc-b` | draft (chain 985) | 261 | 178 | 97 | 0 | 5 | 0 | 1.3 / 1.9 |
| 174 | `/design/tour-a` | draft (chain 985) | 261 | 217 | 103 | 0 | 2 | 0 | 1.3 / 2.2 |
| 175 | `/design/prices-a` | draft (chain 985) | 256 | 198 | 89 | 0 | 3 | 0 | 1.2 / 2.0 |
| 176 | `/design/stor-b` | draft (chain 985) | 254 | 204 | 101 | 0 | 54 | 0 | 1.3 / 1.9 |
| 177 | `/design/ercot-a` | draft (chain 985) | 253 | 135 | 97 | 0 | 2 | 0 | 1.4 / 2.0 |
| 178 | `/design/cust-a` | draft (chain 985) | 252 | 209 | 88 | 1 | 6 | 0 | 1.3 / 2.0 |
| 179 | `/design/dcg-a` | draft (chain 985) | 251 | 203 | 80 | 0 | 2 | 0 | 1.2 / 2.1 |
| 180 | `/design/grid-a` | draft (chain 985) | 250 | 163 | 96 | 1 | 2 | 0 | 1.2 / 2.1 |
| 181 | `/design/firm-b` | draft (chain 985) | 250 | 179 | 102 | 0 | 2 | 0 | 1.2 / 1.7 |
| 182 | `/design/bill-a` | draft (chain 985) | 249 | 223 | 81 | 0 | 2 | 0 | 1.1 / 1.8 |
| 183 | `/design/impact-a` | draft (chain 985) | 249 | 191 | 76 | 0 | 5 | 0 | 1.2 / 2.0 |
| 184 | `/design/tour-b` | draft (chain 985) | 248 | 203 | 107 | 0 | 16 | 0 | 1.1 / 1.9 |
| 185 | `/design/outq-b` | draft (chain 985) | 248 | 200 | 101 | 0 | 54 | 0 | 1.3 / 2.0 |
| 186 | `/design/play-b` | draft (chain 985) | 248 | 172 | 129 | 0 | 11 | 0 | 1.2 / 1.5 |
| 187 | `/design/sever-b` | draft (chain 985) | 248 | 211 | 82 | 0 | 5 | 0 | 1.1 / 1.9 |
| 188 | `/design/fore-b` | draft (chain 985) | 247 | 190 | 81 | 0 | 2 | 0 | 1.3 / 1.9 |
| 189 | `/design/cheap-a` | draft (chain 985) | 245 | 194 | 90 | 0 | 3 | 0 | 1.3 / 1.8 |
| 190 | `/design/demand-a` | draft (chain 985) | 244 | 179 | 85 | 0 | 2 | 0 | 1.1 / 1.9 |
| 191 | `/design/aiq-b` | draft (chain 985) | 243 | 200 | 102 | 0 | 2 | 0 | 1.2 / 1.9 |
| 192 | `/design/bill-b` | draft (chain 985) | 241 | 194 | 92 | 0 | 3 | 0 | 1.2 / 2.0 |
| 193 | `/design/award-b` | draft (chain 985) | 240 | 180 | 91 | 0 | 2 | 0 | 1.2 / 1.8 |
| 194 | `/design/term-a` | draft (chain 985) | 240 | 214 | 87 | 0 | 5 | 0 | 1.1 / 1.9 |
| 195 | `/design/impact-b` | draft (chain 985) | 237 | 171 | 68 | 0 | 3 | 0 | 1.2 / 1.8 |
| 196 | `/design/storage-a` | draft (chain 985) | 235 | 172 | 99 | 0 | 4 | 0 | 1.3 / 1.8 |
| 197 | `/design/peak-a` | draft (chain 985) | 234 | 177 | 97 | 0 | 2 | 0 | 1.3 / 1.7 |
| 198 | `/design/cust-b` | draft (chain 985) | 234 | 189 | 92 | 0 | 6 | 0 | 1.1 / 2.0 |
| 199 | `/design/cond-a` | draft (chain 985) | 233 | 180 | 81 | 0 | 2 | 0 | 1.2 / 1.9 |
| 200 | `/design/demo-a` | draft (chain 985) | 231 | 191 | 83 | 3 | 2 | 0 | 1.1 / 2.8 |
| 201 | `/design/priv-a` | draft (chain 985) | 231 | 190 | 78 | 0 | 8 | 0 | 1.1 / 2.2 |
| 202 | `/design/sever-a` | draft (chain 985) | 231 | 159 | 81 | 1 | 2 | 0 | 1.1 / 1.8 |
| 203 | `/design/award-a` | draft (chain 985) | 231 | 205 | 75 | 0 | 2 | 0 | 1.1 / 1.7 |
| 204 | `/design/map-a` | draft (chain 985) | 228 | 159 | 67 | 1 | 3 | 0 | 1.3 / 2.0 |
| 205 | `/design/storage-b` | draft (chain 985) | 228 | 155 | 76 | 0 | 4 | 0 | 1.3 / 1.7 |
| 206 | `/design/ind-b` | draft (chain 985) | 227 | 184 | 89 | 0 | 2 | 0 | 1.3 / 1.8 |
| 207 | `/digest` | main | 226 | 147 | 113 | 0 | 0 | 0 | 1.4 / 1.8 |
| 208 | `/design/evts-b` | draft (chain 985) | 224 | 135 | 71 | 0 | 2 | 0 | 1.4 / 2.1 |
| 209 | `/design/dc-a` | draft (chain 985) | 223 | 197 | 88 | 0 | 17 | 0 | 1.0 / 1.6 |
| 210 | `/design/qmap-a` | draft (chain 985) | 222 | 172 | 69 | 0 | 2 | 0 | 1.2 / 2.0 |
| 211 | `/design/peak-b` | draft (chain 985) | 221 | 160 | 70 | 3 | 1 | 0 | 1.2 / 1.7 |
| 212 | `/design/ercot-b` | draft (chain 985) | 220 | 157 | 85 | 0 | 4 | 0 | 1.2 / 2.0 |
| 213 | `/design/gnd-a` | draft (chain 985) | 219 | 169 | 71 | 1 | 3 | 0 | 1.3 / 1.7 |
| 214 | `/design/spare-b` | draft (chain 985) | 219 | 169 | 79 | 0 | 2 | 0 | 1.3 / 2.0 |
| 215 | `/design/dcg-b` | draft (chain 985) | 217 | 167 | 89 | 0 | 3 | 0 | 1.2 / 1.8 |
| 216 | `/design/waste-a` | draft (chain 985) | 216 | 142 | 81 | 0 | 2 | 0 | 1.2 / 1.7 |
| 217 | `/design/fore-a` | draft (chain 985) | 215 | 160 | 75 | 1 | 3 | 0 | 1.1 / 1.7 |
| 218 | `/design/card-a` | draft (chain 985) | 213 | 166 | 79 | 1 | 3 | 0 | 1.2 / 1.7 |
| 219 | `/design/alrt-b` | draft (chain 985) | 212 | 162 | 162 | 1 | 2 | 0 | 1.1 / 1.4 |
| 220 | `/design/queue-b` | draft (chain 985) | 211 | 147 | 79 | 0 | 4 | 0 | 1.2 / 1.7 |
| 221 | `/design/map-b` | draft (chain 985) | 210 | 137 | 68 | 1 | 2 | 0 | 1.2 / 1.8 |
| 222 | `/design/alrt-a` | draft (chain 985) | 209 | 157 | 73 | 1 | 2 | 0 | 1.2 / 1.8 |
| 223 | `/design/demand-b` | draft (chain 985) | 208 | 144 | 91 | 0 | 3 | 0 | 1.2 / 1.5 |
| 224 | `/design/own-b` | draft (chain 985) | 208 | 182 | 67 | 0 | 2 | 0 | 1.1 / 1.8 |
| 225 | `/design/priv-b` | draft (chain 985) | 208 | 166 | 80 | 0 | 2 | 0 | 1.1 / 1.9 |
| 226 | `/design/trade-a` | draft (chain 985) | 207 | 160 | 90 | 0 | 2 | 0 | 1.2 / 1.7 |
| 227 | `/design/queue-a` | draft (chain 985) | 206 | 206 | 61 | 0 | 3 | 0 | 1.0 / 1.9 |
| 228 | `/design/prices-b` | draft (chain 985) | 201 | 151 | 80 | 0 | 4 | 0 | 1.2 / 1.6 |
| 229 | `/design/big-a` | draft (chain 985) | 200 | 151 | 45 | 0 | 3 | 0 | 1.1 / 2.0 |
| 230 | `/design/stop-b` | draft (chain 985) | 200 | 159 | 87 | 0 | 5 | 0 | 1.1 / 1.9 |
| 231 | `/design/supply-a` | draft (chain 985) | 199 | 148 | 94 | 1 | 2 | 0 | 1.2 / 1.6 |
| 232 | `/design/play-a` | draft (chain 985) | 198 | 135 | 116 | 0 | 3 | 0 | 1.2 / 1.5 |
| 233 | `/design/wire-a` | draft (chain 985) | 198 | 146 | 72 | 0 | 2 | 0 | 1.2 / 1.9 |
| 234 | `/design/firm-a` | draft (chain 985) | 197 | 128 | 54 | 0 | 2 | 0 | 1.2 / 1.7 |
| 235 | `/design/spare-a` | draft (chain 985) | 197 | 147 | 86 | 0 | 3 | 0 | 1.2 / 1.7 |
| 236 | `/design/hub-b` | draft (chain 985) | 196 | 138 | 86 | 0 | 2 | 0 | 1.1 / 1.6 |
| 237 | `/design/aiq-a` | draft (chain 985) | 196 | 196 | 67 | 0 | 2 | 0 | 1.0 / 2.0 |
| 238 | `/design/gnd-b` | draft (chain 985) | 195 | 75 | 68 | 1 | 3 | 0 | 1.4 / 1.7 |
| 239 | `/design/own-a` | draft (chain 985) | 195 | 169 | 70 | 1 | 2 | 0 | 1.1 / 1.8 |
| 240 | `/design/comp-a` | draft (chain 985) | 192 | 137 | 76 | 0 | 3 | 0 | 1.1 / 1.7 |
| 241 | `/design/evnt-a` | draft (chain 985) | 189 | 139 | 81 | 0 | 2 | 0 | 1.2 / 1.6 |
| 242 | `/design/term-b` | draft (chain 985) | 188 | 162 | 64 | 0 | 7 | 0 | 1.1 / 1.9 |
| 243 | `/design/comp-b` | draft (chain 985) | 187 | 138 | 64 | 0 | 2 | 0 | 1.2 / 2.1 |
| 244 | `/design/pset-a` | draft (chain 985) | 186 | 139 | 58 | 0 | 7 | 0 | 1.1 / 2.0 |
| 245 | `/design/wire-b` | draft (chain 985) | 185 | 137 | 73 | 1 | 3 | 0 | 1.2 / 1.8 |
| 246 | `/design/card-b` | draft (chain 985) | 182 | 136 | 60 | 0 | 3 | 0 | 1.2 / 1.9 |
| 247 | `/design/cond-b` | draft (chain 985) | 182 | 136 | 69 | 0 | 2 | 0 | 1.2 / 1.6 |
| 248 | `/design/hub-a` | draft (chain 985) | 182 | 126 | 77 | 1 | 2 | 0 | 1.1 / 1.6 |
| 249 | `/design/askt-b` | draft (chain 985) | 180 | 136 | 65 | 1 | 3 | 0 | 1.2 / 1.6 |
| 250 | `/design/less-b` | draft (chain 985) | 179 | 139 | 81 | 0 | 4 | 0 | 1.1 / 1.9 |
| 251 | `/design/ind-a` | draft (chain 985) | 179 | 133 | 73 | 1 | 2 | 0 | 1.1 / 1.7 |
| 252 | `/design/sales-a` | draft (chain 985) | 178 | 127 | 62 | 1 | 3 | 0 | 1.2 / 1.6 |
| 253 | `/design/plac-b` | draft (chain 985) | 178 | 130 | 68 | 0 | 2 | 0 | 1.2 / 1.7 |
| 254 | `/design/stor-a` | draft (chain 985) | 177 | 128 | 70 | 0 | 2 | 0 | 1.1 / 1.6 |
| 255 | `/design/qmap-b` | draft (chain 985) | 172 | 125 | 62 | 0 | 3 | 0 | 1.1 / 1.6 |
| 256 | `/design/askt-a` | draft (chain 985) | 169 | 169 | 64 | 0 | 7 | 0 | 1.0 / 1.8 |
| 257 | `/design/state-a` | draft (chain 985) | 168 | 113 | 74 | 0 | 3 | 0 | 1.1 / 1.6 |
| 258 | `/design/trade-b` | draft (chain 985) | 162 | 117 | 62 | 1 | 3 | 0 | 1.1 / 1.6 |
| 259 | `/design/tabl-b` | draft (chain 985) | 161 | 117 | 70 | 0 | 5 | 0 | 1.1 / 1.8 |
| 260 | `/design/demo-b` | draft (chain 985) | 160 | 134 | 68 | 1 | 5 | 0 | 1.1 / 1.7 |
| 261 | `/design/evnt-b` | draft (chain 985) | 160 | 111 | 58 | 1 | 3 | 0 | 1.2 / 1.6 |
| 262 | `/design/plac-a` | draft (chain 985) | 158 | 112 | 58 | 0 | 4 | 0 | 1.2 / 1.7 |
| 263 | `/design/stop-a` | draft (chain 985) | 152 | 112 | 60 | 0 | 2 | 0 | 1.3 / 1.8 |
| 264 | `/design/shut-a` | draft (chain 985) | 148 | 148 | 106 | 0 | 2 | 0 | 1.0 / 1.4 |
| 265 | `/deals/capital` | main | 139 | 139 | 139 | 0 | 1 | 23 | 1.0 / 1.0 |
| 266 | `/tour/1` | main | 133 | 133 | 133 | 0 | 0 | 0 | 1.0 / 1.0 |
| 267 | `/demos/network` | main | 115 | 18 | 83 | 1 | 0 | 0 | 1.5 / 1.2 |
| 268 | `/demos/datacenter` | main | 115 | 16 | 89 | 1 | 0 | 0 | 1.5 / 1.1 |
| 269 | `/demos/battery` | main | 108 | 16 | 82 | 1 | 0 | 0 | 1.4 / 1.1 |
| 270 | `/severance/lease/real` | main | 105 | 105 | 105 | 0 | 0 | 0 | 1.0 / 1.0 |
| 271 | `/severance/finder` | main | 98 | 98 | 98 | 0 | 0 | 0 | 1.0 / 1.0 |
| 272 | `/ask/ercot` | main | 95 | 95 | 95 | 0 | 2 | 0 | 1.0 / 1.0 |

## 2. News: what already exists to reuse

Session 34201, chain 1014. Read from files and git log on main at d941b3e249, 31 December 2026, 06:17 UTC. Nothing was built, run or changed. Counts: `runs/c1014/news_stats.out`, `runs/c1014/findings_stats.out`.

**The answer.** The pictures are fresh and the words are not. The no-model daily chart ran through 30 December and the stories are still collected every day, but nothing has been scored since 12 November. No Digest has been written since 12 November and no Roundup since 8 November. A News block built tomorrow from the newsletter's own output would show news seven weeks old. Publishers' headlines and links are also under a license hold on the site since 21 October, so "scattered articles" from outlets needs a ruling as well as a restart. What can stand tomorrow is the lead fact with a visual: the daily chart, the approved findings, and the finding cards.

**What "paused newsletter" means.** Not one pause but five dated events (a license hold, a spent key, two rulings, a second spent key):

| When | What stopped | Where it is written |
|---|---|---|
| 21 Oct 2026 | `news_index` held whole ("license needed"): story sections of a Digest read as held to a visitor | `site/data/license_status.json`, `site/lib/digest.ts` line 304, `docs/licenses.md` line 17 |
| 12 to 14 Nov 2026 | Last scoring run (12 Nov, 22:06 UTC), last Digest (12 Nov). The Anthropic key hit its console limit on 14 Nov | `news_stories.scored_at`; a session note of 14 Nov |
| 29 Nov 2026 | Samuel's rulings of 16, 28 and 29 Nov: `NEWSLETTERS=off` and `MODEL_STEPS=off` (commit bc039a5974, session 11802). Digest and Roundup neither written nor sent | `warehouse/config/switches.env`, `warehouse/run_daily.sh` lines 569 to 602 |
| 30 Nov 2026 | Samuel's ruling, item 9: `NEWSLETTERS_PAUSED = true`. Digest, Roundup and Email buttons leave the header; pages say "paused" | `site/lib/pages.ts` line 21 |
| 14 Dec 2026 | The key hit its limit again; the API says access returns 1 Jan 2027, 00:00 UTC | a session note of 14 Dec |

### Inventory

| Item | What it holds | How many | Newest | Where | License or hold | Home page with no new data work? |
|---|---|---|---|---|---|---|
| Daily chart ("today's chart") | Title, one-sentence fact with numbers, table, why chosen, points, PNG at two widths (full and 600 px) | 34 records, 20 in December | 30 Dec 2026, weekdays, still running | `docs/digest/charts/<day>.json` and `.png`; `warehouse/analysis/findings/daily_chart.py`; copied to `site/public/digest-charts/` at build; `digestChartDays()` in `site/lib/markdown.ts` | Public federal tables (EIA, ONRR and so on) in the 34 read. 5 records carry a held or proof flag: not examined. `held.json` holds back records a check refused | **Yes.** No model. The home page (`site/app/page.tsx`, "Today's chart") already draws it |
| Daily findings (Research, one a day) | id, date, topic, title, chart (12 chart types, with points), one sentence, source line, table, publisher, read day, CSV | 14 approved | Dated 4 to 17 Dec; approved 5 Dec. Ran out on 17 Dec | `site/data/findings/daily/findings.json`; `site/lib/daily.ts`, `dailyrules.ts`; `components/research/Daily.tsx`, `motion/Stage.tsx`, `HeadlineFigure` in `components/look` | All public tables (Census, EIA and so on), per the file | **Yes.** Best fit for "a lead fact with a visual": figure first, animated chart, sentence. But the newest is 13 days old |
| Thirty new finding candidates | Headline, stake, chart PNG, six-test and reader scores | 30 (16 advised for approval) | 22 Dec 2026; none approved yet | `docs/reviews/review-2026-12-22-findings.md` and its folder of 30 PNGs | "Every table is public" per the review. Internal until approved | **A little:** Samuel's yes on numbers 1 to 16, then they are written into `findings.json`. No model |
| Finding cards (library) | Title, subtitle, chart, callouts (before and after), why, numbers, source line, CSV, Python and Stata files, pictures 1600x900 and 1080x1350 | 14 cards, 11 in the catalogue | Recomputed 26 Dec 2026 | `site/data/findings/*.json`, `site/public/findings/` (65 files); `components/analysis/FindingCard.tsx`, `CardChart.tsx`; `site/lib/findings.ts`; `/research/card/[id]` | Some panels are of held grids and are dropped (`heldMultiples`); `siting_gigawatt` and `siting_flexible` stay shut. Battery cards are hidden from a reviewer (`researchhide.ts`) | **Yes** for the non-held, non-battery cards (gas sets the price, queue, peak hour, negative prices). Evergreen, not news |
| Chart of the week | Template, title, subtitle, model-written note and caption, headline figure, notability score, source line; email and two social PNGs | 7 weeks (W39 to W49, gaps) | W49, made 6 Dec 2026 | `docs/analysis/<week>/`; `warehouse/analysis/run.py`; gallery of 41 templates in `docs/analysis/gallery/` (computed 6 Dec); `ChartOfWeekView` in `site/app/research/view.tsx` | Some templates are of held grids (NYISO regulation): filter needed. Not checked per week | **A little:** stale by 3.5 weeks. Rerunning needs the data lock; the note needs a model (it can run with `--no-model`) |
| Daily Digest | Opening number, four numbers with tables, "What moved" and top ten stories (own headline, sector, why it matters, outlet links), chart, fun fact; email HTML and text | 17 day files | 12 Nov 2026. Stopped | `docs/digest/<day>.md`, `latest.md`, `email/`; `warehouse/news/brief.py`, `email_digest.py`; pages `/digest`, `/digest/[date]`; `renderDigest`, `topItems`, `digestTitle` | Story sections held on the site while `news_index` is held. The numbers block is from public tables | **No** as news: 7 weeks old. The home page now prints "Paused" with a link to the archive |
| Weekly Roundup | Opening number, the week in five numbers, "What mattered" (3), five stories of the week, weekend, chart of the week | 6 issues (W39, W40, W41, W43, W44, W45) | W45, week ending 8 Nov 2026. Stopped | `docs/roundup/<week>.md`; `warehouse/news/roundup.py`; `.github/workflows/roundup.yml`; `/roundup`, `/roundup/[week]`; `renderRoundup` | `/roundup` is "dark: all" in `license_status.json` (news, deals, datacenter tables held) | **No** |
| Stories, raw | Outlet title and summary, link, feed, sector, region, publish time | 40,522 rows, 38 feeds, 81 outlets | 30 Dec 2026: about 370 a day, still ingested | `warehouse/output/news_stories.csv`; `warehouse/news/ingest.py`, `feeds.yaml` | **Internal.** "Outlets' text, kept for scoring and linking, not for republication." Never on a page | **No** |
| Stories, scored | Own headline (model-written), significance, AI and power relevance, sector, region, why, cluster, MW and price where stated | 20,852 scored; 20,220 with a headline | Scored to 12 Nov 2026. 19,670 rows wait unscored | `news_stories` score columns; public companion `warehouse/output/news_index.csv` (`index.py`); rubric `warehouse/news/rubric.md`; `score.py`, `topics.py` | `news_index`: held whole since 21 Oct. Verdicts for Bloomberg, Reuters, FT, WSJ, Utility Dive, Canary, Google: "needs written permission"; Bloomberg's sentence names linking. World Nuclear News: may be public | **No.** Stale and held |
| Shadow scores | A second model's scores of the same stories | 4,748 | 5 Oct 2026 | `news_scores_shadow.csv`; `shadow.py` | Internal, never shown | No, and not needed |
| Fun fact | One verified fact, an optional second line (a pun), sources with saved raw text, kind (history or warehouse) | 53 in the bank: 44 verified, 9 dropped; 32 used; 26 day items | Newest made 12 Nov; newest day item 27 Nov | `warehouse/news/facts/bank.csv`, `items/`; `funfact.py` | Sources are Wikipedia and ERW tables. Rights not checked fact by fact | **A little:** about 12 verified facts are unused (44 verified less 32 used, not matched row by row) and could be drawn from the bank file with no model. A new fact needs a model |
| Newspaper look (components) | `News`, `Plate`, `Key`, `Masthead` wrappers, serif and mono type, `news.css`, `paper.css` | 3 components | Chain 1002, late December | `site/components/news/`; used by `site/app/design/look/*` | Ours | **Yes.** The frame for "scattered, good-looking articles" exists; it holds no news yet |
| Hunt drafts and audit | Candidate findings by family, with charts | 2,751 files, 549 PNGs | 20 Nov 2026 | `docs/findings/`, `warehouse/analysis/findings/hunt.py`, `worker.py`; `/internal/findings` | Drafts: "drafts stay drafts" | No. Internal raw material |
| Email and subscribe | Sign-up form with topics, double opt-in, unsubscribe | 1 page | Sending is off | `site/app/subscribe/page.tsx`, `site/lib/topics.ts`; Resend keys in workflow secrets | Subscriber count not checked | No. Not content |

### Pages that already draw these (all `review` in `site/lib/release.ts`)

- `/` (`site/app/page.tsx`): today's chart, the findings count, and a Digest block that now says "Paused".
- `/digest`, `/digest/[date]`, `/roundup`, `/roundup/[week]`: stored markdown through `renderDigest` and `renderRoundup`, with held story sections replaced by "license needed".
- `/research`: the daily finding (`Daily`), the library (`Library`, `FindingCard`), the chart of the week, the Digest's chart days. `/research/card/[id]` for one card.
- `/internal/findings`, `/internal/research`: the queue of findings that await approval.
- `/subscribe`: the email form.
- `site/app/design/front` (the new front design of 29 and 30 December): reads `todayPacific` and EIA-930 weeks. It holds no news or findings block yet.

### What could stand on a home page tomorrow with no new data work

1. **The daily chart as the lead fact with a visual.** Fresh to 30 December, made every weekday with no model, already has a title, a one-sentence fact and a phone-width picture.
2. **The 14 approved daily findings, as scattered cards.** They are the best-looking pieces in the repository (figure first, animated chart, one sentence, source) and all are from public tables. Honest label needed: dated 4 to 17 December.
3. **The open finding cards** (gas sets the price, queue outcomes, peak hour, negative prices). Recomputed 26 December, with ready pictures in two sizes. Evergreen "analysis", not news.
4. **The newspaper look's frame** (`components/news`). It gives the article layout at once; the content must come from 1 to 3.
5. **Unused fun facts from the bank** (12 verified, unused). A small reader is needed to pick one; no model.

With one decision and no data work: **the sixteen advised findings of 22 December**. Samuel's yes turns them into sixteen more days of lead facts, the first new ones since 17 December.

### What is stale or missing

- **There is no current news.** The newest scored story, the newest Digest and the newest own headline are of 12 November; the newest Roundup is of 8 November. A News block from them would show old news.
- **To restart, three things, in order.** (1) The key: at its limit until 1 January 2027, 00:00 UTC. (2) `MODEL_STEPS=on` in `warehouse/config/switches.env`, landed: Samuel's rule of 16 November asks for an amount approved in chat first. This restarts `news_score` (step in `warehouse/run_daily.sh` line 338), which scores the last two days of stories, at most 400 a run, under the daily cap of USD 1.50 for all model steps. The 19,670 unscored older rows would stay unscored unless a backfill is paid for: cost not estimated here. (3) `NEWSLETTERS=on` (same file) for `brief.py`, `funfact.py` and the Roundup, and `NEWSLETTERS_PAUSED = false` in `site/lib/pages.ts` for the pages. A scored-stories block alone needs only (1) and (2).
- **The license hold is the harder gap.** Even freshly scored, outlets' headlines and links are held on the site since 21 October, and most verdicts are "needs written permission". Model-written headlines with an outlet's name and link are exactly what `news_index` holds and what is held. Showing "articles" from outlets needs Samuel's ruling or permissions; ERW's own findings and charts do not.
- **No article pictures exist.** No story has a photo or illustration, and outlets' pictures are not ours. Every visual in the repository is an ERW chart.
- **The approved findings ran out on 17 December** and the chart of the week stopped at W49 (6 December).
- **`/roundup` is dark in full** under the hold, and the weekly chart's note needs a model.

### Not checked

- The live set (Supabase) was not read; all of this is from files and git log.
- Which 5 daily chart records carry a held or proof flag, and why.
- Each chart-of-the-week template against the held grids.
- The subscriber count, and whether any email was sent after 12 November.
- Whether the findings worker and the weekly hunt are running on the data machine today.
- The rights of each fun fact's source text.
- What a backfill of the 19,670 unscored stories would cost.

## 3. What the grid design left out of main's /grid

**Answer.** `/design/grid` is a new article about one week, not main's tool in a new look. It draws again about a third of `/grid` (the mix, the trade between regions, a regional map that plays) and links to none of the rest: no link on the page leads to main's `/grid`, the network, the project map, Ask, or any of the Grid menu's other pages. Its head's "The grid" link points at the design itself, so Samuel's "could not find the network, the map and the rest of the tool" is exact: of 26 routes, 4 are drawn (3 only in part), 0 are linked, 2 are reached by the head, 20 are absent.

Read from the code of main at `d941b3e249` on 31 December 2026 (UTC). Nothing was built or run.

**How the design links out.** Every outward link of `/design/grid` is in `site/app/design/grid/Sheet.tsx`: the head's ten (Prices to `/design/board`, The grid to `/design/grid` itself, Datacenters `/cost-of-power`, Storage `/storage`, Policy `/policy`, Research `/research`, Forecast `/forecast`, Games `/play/battery`, Data `/data`, About `/about`), the paper's name and mark (`/design/front`), and the foot (`/data`, `/terms`, `/privacy`). `Grid.tsx`, `Map.tsx` and `page.tsx` hold only `#note-n` and `#region` links. Main's `/grid` is two clicks away: the paper's name, then "The grid" under "Inside the warehouse" on `/design/front`, which also lists `/map`, `/demand`, `/curtailment`, `/conditions`, `/congestion`, `/supply`, `/states`, `/industry` and `/queues/places`.

**Main's Grid menu today** (`site/lib/pages.ts`, drawn by `site/components/Nav.tsx`): The grid, Grid conditions, Congestion, Demand growth, Forecast, Industry, Curtailment, Spare power. Every one is `review` in `site/lib/release.ts`. A reviewer's menu is six plain links, of which "Grid" is `/grid`.

| Route on main | What it does for a reader | In the design | What is lost |
|---|---|---|---|
| `/grid` (the frame) | One address for eight grids (ERCOT, CAISO, PJM, MISO, NYISO, ISO-NE, SPP, Lower 48) as tabs, a select of EIA's 13 regions, four view tabs (Network, Mix, Clean, Gravity), an Ask panel beside every tab, a "Tables and licenses" fold. Grid and view are in the address | Absent. The head's "The grid" is the design itself | The eight grid tabs, the four views, every shareable address `/grid?grid=..&view=..` |
| `/grid?view=mix` (also `/mix`, `/mix/v2`, `/mix/stress`) | Opens on the latest hour held (demand, exchange, carbon, the mix in that hour), then nine mix views: Now and by state, The average day, Year after year, Records, How hard the system works, Availability by source, Wind and solar forecasts, Since 2001; "Select grids", any month or year, two grids side by side; a table of every region | Drawn in part: one week's mix by source and hour, the average day of one month in 2019 and now, the yearly mix from 2019, each region's record hour | The latest hour; choice of month, year or grids; by state; since 2001; availability; wind and solar forecasts; the stress view |
| `/grid?view=network` (also `/network`, `/network/v3`) | Every balancing authority of EIA-930 with Canada and Mexico as a network; a panel for each authority; the live week; replay of any day since 2019 with a date picker and "Play the year"; storm views (Uri 2021, the 2025 eastern heat); Prices and Batteries switches; "Trace the power"; the whole state in the address | Drawn in part: a map of 13 regions with the flows between them, "Play the week", tap a region | The authority level; any day but the one week; the storms; prices on the map; the trace; the shareable moment |
| `/grid?view=clean` (also `/emissions`, `/mix/clean`) | CO2 per MWh for each grid: the latest hour EIA has estimated, the last 24 hours, monthly since 2018, the cleanest hours, hourly against annual matching | Absent. Kin only: "Without burning fuel", the share from nuclear, wind, water and sun, 2019 against now | Every carbon figure |
| `/grid?view=gravity` (old `view=exchange`) | The seven grids sized by generation and pulled by imports; the chosen grid's trade with each neighbour, newest hour, last week and last twelve months | Drawn in part: "Its borders" for a region, borders year by year, Canada's exports | The gravity shape; trade by grid operator; the twelve-month table |
| `/grid?grid=<iso>` (the seven `/grid/<iso>` redirect here) | One grid operator's own page: its mix and clean blocks, with "license needed" where a table is held, and a plain page for a held grid | Absent. Texas, California, New York and New England exist as EIA regions; PJM, MISO and SPP have no like | A grid operator as the unit; the held-grid notice |
| `/grid?region=<code>` | One of EIA's 13 regions in the same four tabs, its authorities listed, 35 days hour by hour, any month | Drawn: the "One region at a time" panel, with `?region=` kept in the address | The 35 days and the month picker; the region's authority panels |
| Ask panel on `/grid` (and `/ask`, `/ask/ercot`) | A question box that knows the grid and tab on screen; ERCOT's deep answers; stored example answers | Absent. The front page design has "Ask the warehouse"; this page has none and no link to one | Ask the grid |
| `/grid/caiso/alerts` | The Flex Alert scorecard: how far California's demand fell in alert hours against the model | Absent | The whole page |
| `/conditions` | For one operator: demand against forecast, megawatts out, constraints binding, the scarcity adder and alerts as strips on one time axis; any day or event; two operators side by side; downloads | Absent | The whole page |
| `/congestion` | Binding constraints with shadow prices by operator and year; when a constraint binds; the congestion part of hub and zone prices; downloads | Absent | The whole page |
| `/demand` | Four tabs: As metered (growth since 2019 by year, month and hour), With the weather taken out, Consumption (sales by state and sector), The whole country; downloads | Absent. Kin only: "Its use each year" and the change on last year | The weather view, consumption, month-by-hour growth |
| `/forecast` | The ERW's day-ahead forecast of demand and price for a place with the operator's beside it; any past day against what happened; the report card; two places side by side; downloads | Head only: "Forecast" | Nothing, but nothing on the page says the grid has a forecast |
| `/industry` | Energy use by industry, fuel, state and EIA's projections; two side by side | Absent | The whole page |
| `/curtailment` | Wind and solar curtailed by grid, day, month and hour; where power is under USD 5; what it was worth; downloads | Absent | The whole page |
| `/curtailment/where-when` | Hour by month for a chosen place: curtailed energy or hours below zero; two places; downloads | Absent | The whole page |
| `/map` (Projects) | Every EIA generator and queue position on a US map; filters for kind, grid, technology, status, state and size; a card for each unit; a table by technology; downloads | Absent | The plant map |
| `/map?tab=resources` (also `/resources`) | Wind, sun, geothermal, basins, hydropower and biomass as layers, with plants, queue and datacenters over them | Absent | The resource map |
| `/map?tab=queues` | Each grid's queue by entry year: operating, withdrawn, the median wait | Absent | The queue view |
| `/queues`, `/queues/places` | The queue by grid and technology, what became of past requests, years to operation; the queues outside the seven grids; downloads | Absent | Both pages |
| `/storage` | Three tabs: the battery fleet and its hourly charge and discharge, the build-out, the owners; downloads | Head only: "Storage" | Nothing |
| `/storage/places` | Batteries by balancing authority and state, two side by side | Absent | The whole page |
| `/supply` | Gas storage, stocks, production, trade and positioning against last week, last year and five years; links into the grid's Mix and Network | Absent | The whole page |
| `/states` | One state or two: its mix since 2001, sales and prices, what is built and coming, who runs its grid | Absent | The whole page |
| `/events` | Nine events (Uri, Elliott, the heat waves, COVID) day by day against earlier years; downloads | Absent | The whole page; the network's storm replays have no way in either |
| `/explore/demand-growth`, `/explore/interconnection`, `/explore/ercot-peak-premium` | The three explorers: one table each behind a form of filters, every figure with its source | Absent | All three |

By state: drawn 4 (1 whole, 3 in part), linked 0, head only 2, absent 20.

**The two pages of main in the new frame.** `/design/look/grid` and `/design/look/map` import main's `app/grid/page.tsx` and `app/map/page.tsx` whole inside the newspaper frame (`site/components/news/Look.tsx`), so they keep everything: the eight tabs, the four views, the network, Ask, the map's three tabs and filters. Under "The grid" that frame lists four pages: The grid, Curtailment, The queue, The map. Two faults to know. `/design/grid` links to neither. And the tool's own tabs write `/grid?...` addresses (`gridHref` in `site/lib/gridtool.ts`), so the first click on a grid or a view leaves the new frame for main's page.

**Lost if it replaced /grid today**
- Picking one grid operator from eight tabs. PJM, MISO and SPP have no page at all; California the region is not CAISO the operator.
- The live hour. Main opens on the latest hour held and refreshes hourly; the design shows the last whole week, Sunday to Saturday.
- The Ask the grid panel, with ERCOT's deep answers and the stored examples.
- The network of balancing authorities: the replay of any day since 2019, "Play the year", the storm views, prices and batteries on the map, "Trace the power", an address for any moment.
- The Clean tab: every CO2 figure, hourly and since 2018.
- The mix's history and choices: any month or year, two grids side by side, by state, since 2001, records, availability, wind and solar forecasts.
- The gravity shape and the twelve-month trade table by operator.
- Every old address. `/network`, `/mix`, `/emissions` and the seven `/grid/<iso>` redirect into `/grid?view=..`, which the design does not read; only `?region=` survives.
- The way to the plant map and to every other Grid menu page except Forecast and Storage.
- The "Tables and licenses" fold with each table's license (the design names its tables in "Tables and fine print", with no license beside them).

**Added by the design**
- One instrument: the map, the table, thirteen small weeks and the region's panel share one hour and one region. Main shows one grid at a time.
- A headline that states the week's finding, with the same seven days of earlier years.
- "Who makes it, who uses it": every region in one table, with its mix, made, used, the change on last year, net sent and the gap between the three reports.
- "Play the week" on a map of regions, with a keyboard slider and a phone layout of its own.
- Honest reporting faults said on the page: borders whose two sides disagree, charging counted as use, the over-reported nuclear plant, hours not reported.
- Records by region, the share made without burning fuel in 2019 and now, Canada's exports and every border year by year.
- Eight numbered notes on sources and method at the foot.

**What follows for the roadmap.** The design is a front for the grid section, not a replacement for the tool. The least that closes Samuel's finding is a row of links on `/design/grid` to the network, the mix, clean, Ask, the map and the Grid menu's pages, and a link from each region's panel to that grid's page on main.

## 4. The design tools on hand, and which were used

Chain 1014, session 34204, 31 December 2026, read only. Sources: the records and commit subjects of chains 985, 1001 and 1002 on their branches, `docs/tooling.md`, `.claude/skills/`, this laptop's user folder, the pages' CSS and components on `origin/main`.

**The answer.** Samuel's belief is right for motion: the eight motion skills were installed and read once in chain 985 (21 December) and after that no record and no commit of chains 985, 1001 or 1002 names one of them. For the visual skills it is mostly right: only Impeccable and Hallmark's static lint were run, both as checkers after a page was drawn, almost only on `/design/front`; frontend-design, UI/UX Pro Max and unslop-anything were never applied to any page. No tool shaped a design: every page was drawn by hand from the spec and then read by Claude agents in the roles of readers.

| Tool | Kind | What it is for | On this laptop? | Chain 985 | Chain 1001 | Chain 1002 |
|---|---|---|---|---|---|---|
| `animate` | skill, repository | Build one motion: whether, why, curve, duration | yes (`.claude/skills/`) | installed and read, not applied | no trace | no trace |
| `choreograph` | skill, repository | Order several moving parts as one motion | yes | installed and read, not applied | no trace | no trace |
| `animation-performance` | skill, repository | Keep a motion inside the frame budget | yes | installed and read, not applied | no trace | no trace |
| `review-animations` | skill, repository | Review a motion before it is shown. Only a person can start it (`disable-model-invocation`) | yes | installed and read, not applied | no trace | no trace |
| `gsap-core`, `gsap-react`, `gsap-performance`, `gsap-timeline` | 4 skills, repository | How to write GSAP tweens and timelines | yes, words only | installed and read; "the gsap library is not installed" | no trace | no trace |
| `hallmark` (`sloplint.mjs`) | skill, repository | Audit and polish of a page; a static lint for machine-made tells. By name only | yes; its render check cannot run (no puppeteer-core) | static lint once, "on the home and Thesis Builder pages only" (README:1222) | static lint in every pass of the front page (`pass.sh:13`, 48 passes; findings: kickers over headings, small spacing steps, "as in pass 1" after). Grid and board: no trace | not run: "No tool named Hallmark is on this machine" (thesis_passes.md:6). Done by hand by a reader |
| `unslop-anything` (`detect.js`) | skill, repository | Review a page for generic, machine-made UI | yes | installed and read, never run | no trace | no trace |
| Impeccable | skill, user level | `critique` (design review, scored) and `detect` (static scan) | yes, since 30 December 2026 | no trace | front page only: critique about 21 times (passes 1 to 19 at 23 to 30 of 36 or 40, then 21, 28, 29, one later), detector every pass ("Impeccable: nothing"). Grid and board: no trace | thesis pages: 4 critiques (passes 1, 2, 3, 7), all "DEGRADED: single-context"; 2 without the detector; detector ran twice, 1 finding, a false positive. A fifth was "stopped without a report". Look frame: no trace |
| frontend-design | skill, user level | Direction for a new surface: principles against templated looks | yes, since 30 December | no trace | no trace | no trace |
| UI/UX Pro Max | plugin, user level | Lookup of styles, palettes, font pairings, chart types, 20 GSAP presets | yes, 2.15.0, since 30 December | no trace | no trace | no trace |
| web-design-guidelines | skill, user level | Code review against interface rules | yes, since 30 December | no trace | no trace | no trace |
| react-best-practices | skill, user level | React and Next.js performance rules | yes, since 30 December | no trace | no trace | no trace |
| chrome-devtools-mcp | MCP server, user level | Browser check: screenshots, console, trace | yes (the only user MCP server) | no trace (own scripts over `site/scripts/browser.mjs`) | no trace (own `see.mjs`, `touch.mjs`) | no trace (own `paper_check.mjs`) |
| AccessLint | plugin and MCP, user level | Accessibility of a drawn page, WCAG 2.2 | yes, 0.10.3, since 30 December | used on every design page, through its engine in a script, not `audit_live`: four faults mended (README:1220); the report view "finds nothing" at both widths | no trace | no trace |
| `dataviz` | skill, user level (synced) | Chart form, colour and mark rules | yes | no trace | no trace | no trace |
| Impeccable's five agents (motion reviewer, finish reviewer and others) | agents, user level | Review captured motion; review a finished build | yes | no trace | no trace | no trace |
| Remotion 4.0.535 (`motion/`) | library, own folder | The Roundup's video and post films, drawn from chart rows | in the repository; not checked whether installed | no trace (films by own recorder, `record10.mjs`) | no trace (`film.sh`) | no trace |
| `site/components/research/motion/` (Stage) | own component | A finding's chart that draws itself, with Replay | yes | reused in one Research direction (README:182) | no trace | shows inside `/design/look/research`; readers found it "caught half drawn" |
| framer-motion, motion, gsap, lottie, react-spring | library | Animation in React | none is a dependency of `site/package.json` | none | none | none |

Counted by `runs/c1014/grep_tools.py` (output `grep_tools.out`): of the 26 names, commit subjects of the three branches hold one hit in all, "AccessLint" (`fbfe25aa7b`, chain 985). `frontend-design`, `ui-ux-pro-max`, `web-design-guidelines`, `react-best-practices`, `chrome-devtools`, `audit_live`, `remotion`, `lottie`, `dataviz`, `keyframes`: 0 lines in every chain's records. `animate`, `choreograph`, `gsap`: only in chain 985's install script and its read-through `docs/state/c985/skills/kowalski-gsap.md`.

By page: `/design/front` had Impeccable and Hallmark's lint, as checks. `/design/grid` and `/design/board` (10 passes each): three readers, no tool. `/thesis/paper`: Impeccable four times, weakened each time. The `/design/look` frame: readers only. Motion skills: none on any of the five.

On the machines: `docs/tooling.md` names `samueloldlaptop`, `lab-desktop` and the old `portable-laptop` and says "a third machine has none until the installs ... are repeated there". This laptop is not in it. Here the four user skills, two plugins and the MCP server are present, all installed on 30 December 2026 (about 01:54 to 02:02 UTC), after the three chains ended their design work. The eleven repository skills reached `main` only with landing 88 (30 December, 13:40 UTC); before that they were on the chain 985 and 1001 branches alone, which is why chain 1002's machine had no Hallmark.

### What motion the pages have today

- `/design/front` and `/design/grid`: one motion each, the map. Dots move along the exchange arcs on a canvas (`requestAnimationFrame`, `Lead.tsx:111`, `Map.tsx:113`), with "Play the week", a scrubber and "Pause motion". Under reduced motion nothing moves by itself.
- `/design/board`, `/thesis/paper`, the `/design/look` frame: no motion. Their CSS (`board.css`, `news.css`, `look.css`, `paper.css`) holds 0 `@keyframes`, 0 `animation:`, 0 `transition:`.
- All seven CSS files of the five pages together (1,571 lines): 0 keyframes, 0 animations, 0 transitions, 0 view transitions, 1 `prefers-reduced-motion` rule (`front.css:210`), 45 `:hover` rules that change at once.
- No entrance animation, no eased hover, no transition between pages, no scroll effect anywhere in them.
- The only eased motion in the site's design code is older: `research/motion/motion.css:45`, a 0.45 s fade.

### What the rules said about motion

- `docs/brand.md:96`: "No motion. A change the reader makes is shown at once." Chain 985's own note: "The brand document forbids motion" (`kowalski-gsap.md:29`).
- `docs/design/front_spec.md:52` (Samuel's spec of 24 December, which replaced the brand on that branch): "Motion only where it is the data; with reduced motion the finished picture shows."
- `docs/tooling.md:74`: GSAP "would be a new dependency ... and it is for Samuel to allow". So the rules, not only neglect, kept motion out; no chain asked for them to be lifted.

### Not used at all (chains 985, 1001, 1002)

- `animate`, `choreograph`, `animation-performance`, `review-animations` (read once, applied to no page)
- `gsap-core`, `gsap-react`, `gsap-performance`, `gsap-timeline` (read once; no library)
- `unslop-anything` (installed, never run)
- frontend-design
- UI/UX Pro Max
- web-design-guidelines
- react-best-practices
- chrome-devtools-mcp
- AccessLint's `audit_live` (its engine was run by script in chain 985 only)
- `dataviz`
- Impeccable's motion reviewer and finish reviewer agents
- Remotion
- Hallmark's `polish` and its render check (the static lint alone ran)

Not checked: the ignored `runs/` folders of the old laptops (the detectors' JSON outputs and the readers' briefs of chain 1001 are there, not here); whether a session read a skill file without writing it down; when Impeccable's agents and `dataviz` reached this laptop.

## 5. Ten sites that do this well (read 31 December 2026 UTC)

The answer: on all ten, one visual thing owns the first screen (a silent video loop, a live map, a drawn product, a big picture) and the words sit on top of it or under it in a few dozen; the ERW's front page still leads with sentences and keeps its motion for the tool pages.

How these were read: each host's robots file, then its terms, then its home page as text and once in a browser to count what the source holds (videos, canvases, running animations, style rules). No animation was watched. "From source" means counted in the page that night; word counts are the whole home page as a browser draws it.

### Energy and climate data

**1. Ember** - https://ember-energy.org/
- Home page: a three-word headline and one line over a full-width picture band, then a row of five number tiles (clean share, solar growth, wind growth, fossil change, methane), then four insight cards with pictures, one wide highlight, and a "Graphic of the week". About 60 words before the first cards; about 940 on the page.
- Motion: one muted, looping, autoplaying video the full width of the page at the top; Flourish's live chart loader for charts further down; slider classes on the card rows. From source.
- Take: the lead fact over a silent ten-second loop of the ERW map, with five live number tiles directly under it, each tile a link into its tool.

**2. Climate TRACE** - https://climatetrace.org/
- Home page: a full-screen live map sits behind the headline, a short paragraph, three large counts and an "Ask" box; next a three by three grid of sector cards with satellite pictures; case studies as three photo cards much lower. About 1,290 words on a very long page.
- Motion: two Mapbox GL canvases fill the first screen and a third canvas draws a picture mosaic on the second; one small looping "bob" animation invites the scroll; a line counts sources as they load. From source.
- Take: put the ERW network map behind the lead fact as the background of the first screen, and let the fact's number count up as the data arrives.

**3. Open Infrastructure Map** - https://openinframap.org/
- Home page: the map is the page. Seventeen words in all: the name, three links, a scale bar and the credit line. No stories.
- Motion: one MapLibre canvas the size of the window; movement is the reader's own pan and zoom. From source.
- Take: the ERW map page stripped to the map, a legend and three links, with everything else behind a click on the thing itself.

**4. Canary Media** - https://www.canarymedia.com/
- Home page: one lead story with a wide photograph, a one-line deck and a small author portrait; beside it three or four smaller cards; then numbered editors' picks as large picture cards and a "Chart of the week" column. About 1,760 words, nearly all of it headlines.
- Motion: Lottie is loaded for small drawn accents, Alpine.js opens the menus, five style rules move or scale a card under the pointer; no video, no canvas. From source.
- Take: ERW news as picture cards of three sizes, the largest carrying the day's lead, with the weekly chart in its own standing column beside them.

### Data journalism and visual essays

**5. The Pudding** - https://pudding.cool/
- Home page: no hero at all. A tagline whose ending is built to change, a row of sticker-shaped filters, then the archive: each story a numbered, dated card with a picture, a lowercase title and one line. 27 cards, about 570 words.
- Motion: built with SvelteKit; 22 style rules tilt, turn or scale something under the pointer; no video on the home page. From source. The scroll-driven stories themselves: known by reputation, not seen tonight.
- Take: number and date every ERW finding ("no. 231, Dec 2026") and give each card one sentence and a small tilt or lift on hover, so the list reads as a collection and not a feed.

**6. Our World in Data** - https://ourworldindata.org/
- Home page: a one-line mission, four counters (charts, topics, explorers, articles), two large article cards, then "Data Insights": a chart, a date, a bold sentence and an "Explore" link each. About 1,510 words.
- Motion: little and quiet: a carousel for the insights, one slide-in running on load, charts drawn as SVG that come alive on their own pages. From source.
- Take: the data insight as the ERW's unit of news: one chart, one sentence, and the source and licence in the chart's caption line, reached by a click and nowhere else.

**7. Works in Progress** - https://worksinprogress.co/
- Home page: a magazine front: a lead essay with a wide illustration, large cards that shrink to text-only notes as the page goes down, a custom serif beside a light monospace for labels. Long: about 9,400 words, the one page here that does not ration text.
- Motion: the style sheets carry view-transition rules (4) and scroll-timeline rules (3), so page changes and scroll effects are done in CSS alone; five "shimmer" placeholders run while pictures load. From source.
- Take: view transitions from an ERW news card to its article, the picture growing into the article's head, with no animation library added.

### Products admired for motion and restraint

**8. Linear** - https://linear.app/
- Home page: a two-line headline, two buttons, and the product itself drawn below in HTML and SVG (336 SVG elements, no video, no canvas). About 620 words on the whole page; features are a title, one line and an arrow.
- Motion: 128 keyframe sets in the CSS, three running on load (a frame settling into place, a parallax on the composer, a blinking caret), and 75 reduced-motion blocks that switch them off. From source.
- Take: show a working ERW tool (the price board or the battery page) as the hero in place of a description of it, and write a reduced-motion rule beside every animation.

**9. Vercel** - https://vercel.com/
- Home page: about 250 words in total. A two-word headline, two buttons, three one-line statements, and one drawn graphic in the middle of the first screen; customer numbers lower down as short lines.
- Motion: a single 1080 by 720 canvas carries the hero graphic; 99 keyframe sets and 42 reduced-motion blocks in the CSS. From source. What the canvas draws: not seen tonight.
- Take: a word budget. Vercel says what it is in 250 words; give the ERW home page the same ceiling and move the rest behind cards.

**10. Datawrapper** - https://www.datawrapper.de/
- Home page: a headline, one sentence and one button over a collage of real charts with the editor layered on top; then rows of example charts and a strip of charts made by named newsrooms. About 890 words.
- Motion: five muted looping videos of the tool in use, a fade-and-zoom entrance on the hero, and eight marquee tracks that scroll the chart strip on their own; five reduced-motion blocks. From source.
- Take: a slow marquee of real ERW charts, each a link to its page, and short silent loops of the tools (the demo recorder already makes them).

### Patterns seen in most of the ten

1. One visual owns the first screen: a video loop, a live map, a canvas or the product itself; the headline is two to eight words (nine of ten, The Pudding the exception).
2. Numbers come as tiles or counters straight under the headline, three to five of them, each a link (Ember, Climate TRACE, Our World in Data; Global Energy Monitor too).
3. Stories are picture cards with one line each, in two or three sizes, and a weekly chart has a standing slot (Ember, Canary Media, Our World in Data, The Pudding).
4. Motion is small and native: CSS keyframes, muted loops, marquees, a lift on hover. Only Canary Media showed an animation library (Lottie); the rest showed none by name, though a bundled one cannot be ruled out. The careful ones pair motion with reduced-motion rules.
5. Sources are never a home page section: they sit in a chart's caption or one click away (Our World in Data, Climate TRACE, Ember).

Closed and skipped: Electricity Maps (terms could not be read, 403), Kontinentalist (terms bar automated access), Rest of World and Flourish (robots name Anthropic's agents), Stripe (terms bar robots), Visual Capitalist and FlowingData (robots refused, 403), Observable (429). Read but not chosen: Global Energy Monitor. Never asked: Grid Status, Modo Energy, Halcyon, Reuters Graphics.

## 6. Three proposals

In words and boxes. Nothing here is built. Each ends with what Samuel picks.

### 6a. The home page, three versions that differ in kind

**The answer.** Pick the kind first: an instrument (A), an edition (B) or a front door (C). The recommendation is A's first screen with B's cards under it. All three drop the same things from the home page: the fourteen-price board, the two feature studies, the index of every tool, "Sources and methods", "A confession" and "Faults in our sources".

Why "A confession" is there: Samuel's own spec of 24 December asked for it (`docs/design/front_spec.md`, order 7: "one confession in ERW's voice"). It can move to About or go.

What "news" can honestly be on 1 to 3 January: the warehouse's own findings and charts, dated. Outlets' stories cannot stand yet (section 2: nothing scored since 12 November, and their headlines are under a license hold). So the cards below are findings, the daily chart, the chart of the week and policy items. A band named "News" that holds them should be named for what it is: "From the warehouse" or "This week".

**Version A. The instrument: the map is the page.**

```
+----------------------------------------------------------------+
| ERW   Prices  Grid  Build  Tools  News  Learn        [ Ask ]   |
+----------------------------------------------------------------+
|                                                                |
|   THE WEEK ON THE WIRES                (the map, full width,   |
|   New England imported                  in ink, playing the    |
|   18% of its power                      week by itself)        |
|   [ Play ]  20 to 26 December  (1)                             |
|                                                                |
+-------------+-------------+-------------+-----------+----------+
| Texas power | Gas         | Oil         | Demand    | Batteries|
| $ figure    | $ figure    | $ figure    | GW now    | GW now   |
+-------------+-------------+-------------+-----------+----------+
|  second screen: three cards (one large, two small) + the       |
|  chart of the day                                              |
+----------------------------------------------------------------+
```

- First screen: the map behind one fact of twelve words at most, a play button, five number tiles that are doors into tools.
- News: the second screen, one large card and two small, with today's chart in a standing slot.
- What moves: the map plays the week on a loop (the data itself); the lead number counts up once; a tile ticks when its price refreshes; a card grows into its page (a view transition, CSS only).
- Word budget: 250 on the page; first screen 40 at 1440 and 25 at 390.
- Kin among the ten: Climate TRACE, Ember, Open Infrastructure Map.

**Version B. The edition: the news is the page.**

```
+----------------------------------------------------------------+
| ERW   Prices  Grid  Build  Tools  News  Learn        [ Ask ]   |
+----------------------------------------------------------------+
|  Wednesday, 31 December                                        |
| +------------------------------------+ +---------------------+ |
| | LEAD FINDING                       | | card: chart of the  | |
| | one sentence with its number       | | week                | |
| | [ its chart, large, drawing itself ]| +---------------------+ |
| |                                (1) | | card: policy, due   | |
| +------------------------------------+ +----------+----------+ |
| +-----------+ +-----------+ +--------+ | card     | card     | |
| | finding   | | finding   | | price  | | finding  | the map  | |
| | no. 31    | | no. 30    | | mover  | |          | (small)  | |
| +-----------+ +-----------+ +--------+ +----------+----------+ |
+----------------------------------------------------------------+
```

- First screen: one lead finding with its chart, and four to six cards in three sizes around it, each one sentence and one picture. Numbered and dated, like a collection.
- News: all of it. The home page and the News tab are the same thing at two lengths.
- What moves: the lead chart draws itself once; cards lift on hover; a card opens into its article with its picture growing into the head; a thin strip of prices slides under the menu.
- Word budget: 350 on the page; first screen 70 at 1440 and 35 at 390.
- Keeps the newspaper look Samuel liked. Its risk: it needs a new lead every weekday. The daily chart gives one with no model; the findings give sixteen more once approved.
- Kin: Canary Media, Our World in Data, The Pudding.

**Version C. The front door: the tools are the page.**

```
+----------------------------------------------------------------+
| ERW   Prices  Grid  Build  Tools  News  Learn        [ Ask ]   |
+----------------------------------------------------------------+
|        The live record of the US energy system.                |
|        [ Ask the warehouse a question ............. ]          |
|                                                                |
| +-----------+ +-----------+ +-----------+ +-----------+        |
| | Prices    | | Grid      | | Datacenters| | Batteries |       |
| | (a silent | | (a silent | | (a silent | | (a silent |        |
| |  loop of  | |  loop)    | |  loop)    | |  loop)    |        |
| |  the tool)| |           | |           | |           |        |
| +-----------+ +-----------+ +-----------+ +-----------+        |
|  TODAY: one fact, one small chart ........................ (1) |
+----------------------------------------------------------------+
```

- First screen: one line on what the ERW is, the Ask box, four or five doors, each a silent ten-second loop of the real tool (the demo recorder in `motion/demos` already makes these).
- News: one "Today" band under the doors, one fact and one chart; the rest is on the News tab.
- What moves: the loops (play on hover on a desktop, the first plays by itself); a slow strip of real charts further down.
- Word budget: 200 on the page; first screen 30 at 1440 and 20 at 390.
- Best for the investor who arrives cold. Its risk: it shows no finding of its own on the first screen, and Samuel "loves a lead fact with a visual".
- Kin: Linear, Vercel, Datawrapper.

**How far can it be pushed?** Further than these pages went, because the rules held it back and not the tools (section 4: the brand says "No motion", the spec of 24 December "Motion only where it is the data"; no page has one eased transition). Lifting that one rule allows, with CSS alone and no new library: entrances, drawn charts, count-ups, eased hovers, view transitions between pages, scroll-driven scenes. With a library (GSAP: its license is unread and it is Samuel's to allow) timelines and scroll stories of the Pudding's kind become cheap. The limit is not technique. It is three things: every motion needs a reduced-motion twin, the map must still work at 390, and a number may not move in a way that misstates it.

**For Samuel:** A, B or C, or A's top with B's cards (recommended). Whether "Motion only where it is the data" is lifted. Whether GSAP is allowed or CSS only (recommended for 1 to 3 January: CSS only).

### 6b. The menu

**The answer.** Six tabs in place of ten links, each with three to five sub-tabs, and About and Data in the foot. With a News tab the newsletter's pages have a home; without one they sit under Research. Recommended: with News, named "News" only once outlets' stories may be shown, "This week" until then.

| Tab | Sub-tabs | Pages given a place here |
|---|---|---|
| **Prices** | Board, Power, Fuels, Equities | `/board`; `/prices`, `/prices/compare`, `/explore/ercot-peak-premium`; `/supply`; `/equities`; `/contracts` (internal) |
| **Grid** | Now (network, mix, clean, trade), Conditions, Demand, Curtailment, Events | `/grid` and its four views and seven operators, `/grid/caiso/alerts`; `/conditions`, `/congestion`; `/demand`, `/forecast`, `/industry`, `/explore/demand-growth`; `/curtailment`, `/curtailment/where-when`, `/shoulder`; `/events` and its nine |
| **Build** | Map, Datacenters, Storage, Companies and deals, States | `/map` (projects, resources, queues), `/queues`, `/queues/places`, `/explore/interconnection`; `/datacenters`, `/ai-energy`; `/storage`, `/storage/places`; `/companies`, `/deals`, `/deals/capital`; `/states`; `/policy` |
| **Tools** | Batteries, Generators, Datacenters, Thesis Builder, More | `/cost-of-power/battery`, `/cost-of-power/battery/awards`, `/battery/customer`; `/cost-of-power/seller`; `/cost-of-power`; `/thesis`, the three theses, `/reports/draft/*`; `/impact`, `/severance`, `/severance/finder` |
| **News** (or **This week**) | Today, Findings, Digest, Roundup | the day's lead and chart; `/research`, `/research/[week]`, `/research/card/[id]`; `/digest`; `/roundup`; `/subscribe` |
| **Learn** | Games, Tour, Bills, Problem sets | `/play/battery`, `/play/ev`; `/tour`; `/learn/bill`; `/learn/problems` |
| *(the head's right)* | Ask | `/ask`, `/ask/ercot` |
| *(the foot)* | About, Data and methods, Terms, Privacy | `/about`, `/data`, `/data/methods/*`, `/data/standard`, `/data/licenses`, `/data/faults`, `/terms`, `/privacy`, `/start`, `/demos` |

Without a News tab: five tabs. `/research` goes under Tools as "Research", the lead and the cards live on the home page only, and `/digest`, `/roundup` and `/subscribe` go to the foot under "Newsletters (paused)".

Three things this settles:

- **Policy** moves from a head link to Build. If Samuel wants it on top, it is the natural seventh tab.
- **Sub-tabs are a second row under the head**, the same on every page of a tab, so the grid's network and map are one click from any grid page. This is the mend for "could not find the network, the map and the rest of the tool".
- **Not placed, to retire or keep out of the menu:** `/home/v2`, `/attention`, and the 134 drafts of chain 985 under `/design/` (half of the 272 pages counted in section 1).

**For Samuel:** with or without News; its name; whether Policy is a tab; whether the drafts come off main.

### 6c. One rule for text and sources

**The answer.** A word budget by page type, held by a test, and no sources or methods section on any page: a source is reached by clicking its citation.

**The budget** (words a reader sees with nothing opened, the menu and foot not counted):

| Page type | Examples | Whole page | First screen, 1440 | First screen, 390 |
|---|---|---|---|---|
| Home | `/` | 250 to 350 | 40 to 70 | 25 to 35 |
| Section front | `/grid`, `/board`, News | 400 | 60 | 35 |
| Tool | batteries, datacenters, the map, the games | 300 before a reader acts | 50 | 30 |
| Finding or article | a card's page, a digest item | 300 | 60 | 40 |
| Report | a thesis, an event study | 150 a screen, and a first page of 250 | 60 | 40 |
| Reference | `/data`, methods, terms, privacy | no budget; never in a tab, reached from the foot or a citation | | |

Beside it, four plain rules: one idea a screen; a headline of twelve words at most; no paragraph over three lines at 1440; a control's label is two words, its help is behind an "i".

**Sources behind the citation.**

```
   Texas power fell to [its price] (1)    <- the figure and a small mark
                              |
                              v   click or tap
              +---------------------------------------+
              | ERCOT hub average, real time          |
              | Table: iso_rtm_hub_prices             |
              | Read: [the day and hour it was read]  |
              | Method  .  Download CSV  .  License   |
              +---------------------------------------+
```

- Every figure, chart and table carries one small mark. A click opens a card with the source, the table, when it was read, and links to the method, the file and the license.
- The "Sources and methods", "Tables and fine print", "Decisions on this page" and "what each figure counts" blocks leave the pages. Their words move to the methods pages, which stay and are linked from the card and the foot.
- A tool's assumptions ("decisions") become one drawer opened from a single button, "Assumptions", in place of a tab.
- This keeps the repository's rule that every number traces to its source: the trace is one click from the number, where today it is a screen or more away at the foot.
- What it costs: tests pin some of these blocks by their words (the build must find and mend them), and a held grid's "license needed" notice must stay visible on the page, not behind a click.

**For Samuel:** the numbers in the budget; whether the test fails a build or only warns for the first month (recommended: warns on old pages, fails on new ones).

## 7. What a build of 1 to 3 January could finish

**The answer.** Three days finish a new home page, the menu with sub-tabs, the citation card in place of every sources section on the new designs, and a cut of the worst pages to budget: about fifteen pages done well, not the whole site. They do not finish the text of every page, real news from outlets, or the reports.

Sizes are for chains of agents on two machines, with each landing held to the full gate (about 40 minutes) and rule 8's snapshot. "Half a day" is about six hours of a window.

**Before anything, on 31 December (Samuel's words, no build):**

1. Home page: A, B or C (6a). Motion rule lifted or not. CSS only or GSAP.
2. Menu: with or without News, its name (6b).
3. The budget's numbers (6c).
4. Yes or no on the sixteen advised findings of 22 December (they are the home page's news).
5. Whether these land as the real pages (`/`, `/grid`, `/board`, `/thesis`) or stay previews.
6. Room on lab-desktop's drive C. It is the only machine that lands, it had 4 to 10 GB free on 30 December, and a gate needs about 6.

**The order, with honest sizes:**

| # | Piece | Size | Day | Depends on |
|---|---|---|---|---|
| 1 | The shared kit: the citation card, the motion pieces in CSS (count-up, drawn chart, card lift, view transition, each with a reduced-motion twin), the word-budget test that reads drawn pages | half a day | 1 Jan | decisions 1 and 3 |
| 2 | The head with six tabs and a sub-tab row, every page given its place, on the new frame | half a day | 1 Jan | decision 2 |
| 3 | The home page in the picked version, its cards fed by the daily chart and the approved findings | one day, with two rounds of Samuel's eyes | 1 to 2 Jan | 1, 2, decision 4 |
| 4 | Sources behind citations on the front, grid, board and thesis front: their four blocks removed, the words moved to methods pages, the pinned tests mended | half a day | 2 Jan | 1 |
| 5 | The grid: the design becomes the tab's front, with the sub-tab row leading to the network, mix, clean, trade, map and Ask on main's tool in the new frame; the tool's own links kept inside the frame | half a day | 2 Jan | 2 |
| 6 | The price board: one screen of what moved, the tables behind sub-tabs, text cut to budget | half a day | 2 Jan | 1, 2 |
| 7 | The Thesis Builder front: one screen an investor can be sent (what it is, one finding with its chart, three theses as cards, one button) | half a day | 3 Jan | 1 |
| 8 | The tool frame, made quiet: one row of sub-tabs, "Decisions" renamed "Assumptions" and moved to a drawer, on the fifteen framed tool pages | half a day for the frame, then about an hour a page for its text: five to eight pages | 3 Jan | 1, 2 |
| 9 | Landings: three to four in the three days, each with its gate, snapshot and a phone read | about an hour each, in the windows the daily runs leave | each day | drive C |

**What it could not finish:**

- **The text of every page.** Section 1 finds 111 of 124 working pages over 300 words and 68 over 1,000. At an hour a page by hand, the three days reach the home page, four section fronts and five to eight tools. The rest wait, with the budget test warning on each.
- **News from outlets.** The key returns on 1 January, scoring needs an approved amount, and the license hold needs a ruling or permissions. The home page ships with the warehouse's own findings.
- **A new lead every weekday without a person.** The daily chart gives one. A finding a day needs approvals to keep coming, or a rule that lets the best-scored one stand by itself.
- **Reports** (LNG and the other theses): later, by his word.
- **The network and the plant map drawn again in the new look.** They are kept whole inside the new frame, not redrawn. A redraw of the network alone is a week.
- **Scroll stories and timelines.** Possible with GSAP, which is not allowed yet. CSS carries the first build.
- **The 134 drafts of chain 985.** Not worth budget work. Take them off main or leave them unlisted.
- **The phone at the same polish.** Every piece is checked at 390, but three days buy one careful phone pass, on the home page.
- **A proof it no longer looks machine-made.** That is Samuel's eye. Plan two looks a day at fixed hours, and use the visual skills this time as makers, not as checkers after the fact (section 4).

**Risks that could take a day away:** drive C on lab-desktop; Vercel's deployment limit (every push of a `wip/` or `task/` branch counts; it stopped deployments on 21 October and 10 December); tests that pin the old words and blocks; the daily runs' hours, 14:00 to 16:15 UTC, when nothing lands.

## How this was made, and what to know

- **Sessions.** 34200 (the count, sections 6 and 7, the assembly), 34201 (news), 34202 (the grid), 34203 (the ten sites), 34204 (the tools). The range 34200 to 34299 was free: no report, prompt, branch or queue file named one.
- **Read only.** Nothing was built, landed or loaded. No model call was made. The live site was read through the internal view: 285 addresses at two widths, and ten headings reads. No question was sent to Ask.
- **The web.** For section 5 each host's robots file and terms were read before its home page; eight hosts were found closed and left. The hosts table is in the main checkout at `runs/c1014/part5_hosts.md` (outside git).
- **Sync.** `scripts/sync.py` pulled main (270 commits) and began restoring 54 tables that were behind, at about eleven minutes a table. The system stopped it for low memory after the first. It was not started again: this chain reads no table. A part-written file, `warehouse/output/eia930_all_interchange.csv.restore`, is left in the main checkout. The next sync restores the rest.
- **Memory.** The same stop ended the count at 270 of 285 pages; the last 15 were read in the foreground and nothing was lost.
- **Readers.** The agents in sections 2 to 5 are Claude agents. Their claims were read, not each checked again: section 3's "left the frame on the first click" is from code, not seen in a browser; section 5 watched no animation.
- **Choices made without a person.** The count reads the live site, not a local server. "Every page a visitor can reach" was taken as every page of the site as the internal view shows it, since a visitor reaches only the four demo pages. Reference pages are counted but kept out of the sums. The 134 drafts of chain 985 are in the table because they are design pages in review.
