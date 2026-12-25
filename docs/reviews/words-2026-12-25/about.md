# 82. About (`/about`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: Who makes these figures, and why should I trust them?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 82.1 | **Title** | About the ERW | About the Energy Research Warehouse | |
| 82.2 | **Under the title** | The Energy Research Warehouse is a new live, harmonized reservoir of energy data built at Stanford's GSE, Doerr, and Engineering schools. | (no change) | |
| 82.3 | **Try first** | (nothing) | Under One format for every source, see how three grid operators each publish their own prices, then the same prices in one table. | |
| 82.4 | the first section | The data architecture | How the data is put together | |
| 82.5 | the three counts | Rows in the warehouse | Rows of data we hold, open or not | |
| 82.6 | the three counts | Tables | Tables we hold | |
| 82.7 | the three counts | Public | Of these, free to publish | |
| 82.8 | the first section | One shape | One format for every source | |
| 82.9 | under that heading, the first table | Before | As they publish it | |
| 82.10 | the first table | The same price as each grid publishes it | Real-time prices at three trading hubs, each as its operator publishes it | |
| 82.11 | the first table | As the grid publishes it, Its time and place, Its price | Grid operator, Time and place, as written, Price, as written | |
| 82.12 | the second table | After | As it stands here | |
| 82.13 | the second table | The same prices in the ERW's table | The same prices in one table of ours, by the quarter hour | |
| 82.14 | the second table | entity, ts_utc, value, unit | Place, Quarter hour beginning (UTC), Price, Unit | |
| 82.15 | the first section | One context layer | One set of tables behind every page | |
| 82.16 | the map of tools and tables | Choose a tool to see the tables it reads, or a table to see every tool that reads it. | Pick a page to see its tables, or a table to see its pages. | |
| 82.17 | the second section | How data gets in | How a figure gets in | |
| 82.18 | its five steps | Read: The ERW reads the publisher's own file and keeps a copy exactly as received. | We read the publisher's own file and keep a copy exactly as it came. | |
| 82.19 | its five steps | Reshape: Its rows become one of three shapes, in UTC and standard units. | Its rows are put into one format, on one clock, in the same units. | |
| 82.20 | its five steps | Record: Each table names its source report, the time it was read and its license. | Each table names its report, the day it was read and its license. | |
| 82.21 | its five steps | Serve: The table is loaded for the tools and kept for a numbered release. | The site's pages read it; Data and methods says if it can be downloaded. | |
| 82.22 | at the foot | How the Digest and the Roundup are made: their method. | How the Digest, our daily energy news, and the weekly Roundup are made | |
| 82.23 | Message: always, under How the data is put together | Two things. Every source is standardized and consolidated into one shape. And one context layer: the tools below read the same tables, never a copy of their own. | Every source is put into one format, so that a price from Texas can stand beside one from California. Every page draws on the same tables, so that a figure is the same wherever you meet it. | |
| 82.24 | Message: the count of our data did not load | no data for the live catalogue: {reason} | The count of our data did not load: our database did not answer. Please open the page again in a few minutes. | |
| 82.25 | Message: always, under the counts of our data | The site's tools read {n} tables with public rows, {n} rows, from {n} publishers and {n} source reports. | The figures on this site come from {reports} reports by {publishers} publishers. | |
| 82.26 | Message: always, under the counts | Counted from the site's catalogue; last updated {date}. | Counted on {date}. | |
| 82.27 | Message: the reader points at the i beside the counts | A table is counted when some of its rows may be republished; rows a publisher has not cleared are held, and a table whose every row is held is not counted. Rows counts every row of those tables, held rows and rows older than the site shows included. | We hold more than we may show. The first two counts take in everything; the last is what publishers allow us to publish, older figures included. ERW's own work, news outlets and grids we may not show are not counted among the publishers. | |
| 82.28 | Message: always, over the two tables of prices | The real-time price at a trading hub, as three grids publish it and as one table holds it. | Each grid operator publishes a price of power every five or fifteen minutes, under its own column names, clock and codes. Below are rows from Texas, California and the central plains, then the same prices in one table, averaged over each quarter hour. | |
| 82.29 | Message: always, over the map of tools and tables | Two tools name the tables they read, shown here. Ask queries the public tables a question needs, each Research finding names its own table, and Thesis Builder charts EIA series from the warehouse. | The drawing shows {the pages drawn}. Ask, which answers questions, picks the tables each question needs; every article under Research names the table its figures come from. | |
| 82.30 | Message: the map of tools and tables did not load | no data for the lineage map: {reason} | The map of tools and tables did not load: our database did not answer. Please open the page again in a few minutes. | |
| 82.31 | Message: always, the third of the five steps | Check: Every table is checked by code. One that fails is not published. | A program checks every table for missing columns, wrong units, repeated rows and times out of step. One that fails is not published. Whether a published figure is right is a harder question: the errors we have found have their own page. | |
| 82.32 | Message: always, under the five steps | Of the {n} tables, {n} are computed by the ERW from other tables and {n} hold fields a model read from filings or news. Each table says which. | Of the {tables} tables these pages draw on, we worked out {derived} from other tables, and in {read} an AI model took details such as a name, a date or a price from filings, news or web pages. Each table says which. | |
| 82.33 | Message: always, under the five steps | A row is shown only when its publisher allows republication. | A figure is shown only when its publisher allows it. | |
| 82.34 | Message: the reader points at the i beside that sentence | A table computed from other tables takes the most restrictive license among them. The license of every table and every source is listed on the data page and in the terms. | A table worked out from others follows the strictest license among them. Data and methods lists the license of every table, and Terms that of every source. | |

**Kept as they are:** About the Energy Research Warehouse; About, Data and methods, Terms; Every table and source; Who builds it; Words this site uses.

**Defined on this page, on pointing at the word:**

- GSE: Stanford's Graduate School of Education
- Doerr: the Stanford Doerr School of Sustainability
- harmonized: put into the same units, clock and names, so that figures can be compared
- grid operator: whoever runs a region's high-voltage grid; in seven regions, also its market
- real-time price: the price set every few minutes as the power is used
- UTC: the world's standard clock, in winter six hours ahead of Texas, eight of California
- live: updated every day, and the newest power prices every fifteen minutes
- hub: a set of points on the wires whose average price stands for an area
- filing: a document that a company or a utility must hand to its regulator

**To know:**

- The line under the title is Samuel's and stays, word for word. All six readers of two rounds stopped at it: a warehouse that is also a reservoir, 'live' heard as second by second, 'GSE' read as Fannie Mae. If he would change it: 'Public figures on US energy, collected from their publishers and put into one format, so that a price from Texas can stand beside one from California. Built at Stanford's schools of education, sustainability and engineering.'
- Third count, 'Public' (616 tables, 178,828,531 rows on 25 December 2026): it takes in 59 tables, 5,267,461 rows, that the site's own license record (site/data/table_verdicts.json) calls unsettled, 50 of them 'license needed'. Free to publish are 557 tables with 173,561,070 rows. warehouse/metadata/build_status.py should count by the license record before the opening; until it does, the new label is not true either.
- A stranger's one wish: near the top, what the data covers and two or three questions it answers, each with its link. Three that the other pages already answer: what homes in your state pay, what a grid battery could have earned, where electricity use is growing.
- The glossary (site/lib/glossary.ts) has its own older definitions. It must take those of terms.csv, or two pages will explain one word in two ways.
- The page prints four counts of our own data one under another. One line of them is enough.

**What its last readers took it for:**

- The venture partner, who would not click: It tells a newcomer what this Stanford energy database is, how numbers from outside publishers get cleaned, checked and cleared for showing before they appear on the site, and who is behind it.
- The graduate student, who would click: It explains how a Stanford group gathers energy numbers from many publishers, tidies them into matching tables and checks them, and who does the work, so that you can decide whether to trust the site.
- The grid engineer, who would click: It is there to convince me the site's numbers can be trusted: who collects them, how raw files from different operators are cleaned and checked, and what the licenses let them show.
