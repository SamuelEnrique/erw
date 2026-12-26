# 74. Energy per AI query (`/ai-energy`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: How much energy does one question to an AI use, and who says so?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 74.1 | **Title** | Energy per AI query, as published | The energy AI uses, as makers and researchers report it | |
| 74.2 | **Under the title** | Each figure the publications read so far print for the energy of an AI query, a training run, a deployment or a fleet (a model maker's, a cloud operator's or a peer-reviewed paper's), not every figure ever printed, in the publication's own words, with its date and what it measures. | A typical text question to Google's Gemini assistant took 0.24 watt-hours of electricity in May 2025, by Google's own measurement: less than an average US home uses in one second. | |
| 74.3 | **Try first** | (nothing) | Under What was measured choose A question to Gemini: Google itself gives three figures for it, depending on what is counted. | |
| 74.4 | **In the menu** | AI energy use | Energy AI uses | |
| 74.5 | over the table | What is measured | What was measured | |
| 74.6 | What was measured: the first choice, and the two for one question | Every measure; energy per prompt; energy per query | Everything; A question to Gemini; A question to ChatGPT | |
| 74.7 | What was measured: the choices for models in a study | energy per inference; energy per 1,000 inferences | One answer, in a laboratory study; A thousand answers, in a laboratory study | |
| 74.8 | What was measured: making a model | energy of a training run | Training one model | |
| 74.9 | What was measured: one model in use | energy of a deployment | Running one model online while a study measured it | |
| 74.10 | What was measured: everything behind one model | energy of all the experiments of a project | Every experiment behind one model, its final training among them | |
| 74.11 | What was measured: the last choice | energy of a fleet in a year | A whole company in one year | |
| 74.12 | over the table, the second list | Order: Publisher, A to Z; What is measured, A to Z; Date, newest first; Date, oldest first | Order: Publisher, A to Z; What was measured; Newest first; Oldest first | |
| 74.13 | beside the two lists | The order shown first | why there is no order by size | |
| 74.14 | the three figures under the title | Figures; Publications; Newest | Figures; Publications they come from; Newest publication | |
| 74.15 | over the table | Every figure, as printed | Every figure, in its publisher's own words | |
| 74.16 | the table | Publisher; Figure; Publication; What it measures; Of what; The publication's words | Publisher; Figure; Publication; What was measured; Which model or company; Its own words | |
| 74.17 | over the list at the foot | The publishers | Who published these figures | |
| 74.18 | Message: always, a small line under the opening line (today it stands behind a mark there) | Each publication measures something of its own: one prompt, a thousand inferences, a training run, a deployment, a year of a fleet. Most figures are not comparable with one another, and the page sets none against another. | Makers and researchers count in different ways, some only the chips, others the datacenter around them, so most of these figures cannot be compared. What they measure differs too: one question, the training of a model, or a company's whole year. | |
| 74.19 | Message: a reader points at the note that no figure is ours | No figure is averaged, summed, converted to another unit or ranked. Each is the number the publication printed, read by a session from the publication's saved copy. | Each figure is the one its publisher printed, in the publisher's own unit. We have changed none. | |
| 74.20 | Message: always, over the table | A fleet's figure is a company's whole consumption in a year, as the company reports it (its data centers, or its data centers and offices together): AI and every other use in it, wherever the company runs them, not the United States alone. No figure here gives AI's share of a fleet. | A company's yearly figure covers AI and everything else it used electricity for, all over the world: its datacenters, and for some its offices too. None of these figures says how much of that was AI. | |
| 74.21 | Message: always, under the number of publications | {n} of them peer-reviewed papers, counted only where the page the ERW read names the venue | {n} of them peer-reviewed; the others are the companies' own papers, reports and posts | |
| 74.22 | Message: always, under the newest publication | {company}: {title}. A date is the one the publication prints, or, for a company report that prints none, the date of the post that launched it | {company}: {title}. Where a report prints no date, we give the day the company announced it. | |
| 74.23 | Message: a reader points at 'why there is no order by size' | By publisher, A to Z, then by date: the page's own choice. No order by the figure's size is offered, so no company is ranked. | The figures measure different things, so an order by size would rank companies wrongly. | |
| 74.24 | Message: a reader points at a figure | Basis: {basis}. Source: {title} ({address}), page {n}, as saved on {day} (sha256 {code}). | What was counted: {basis}. From {title}, page {n}, as we read it on {day}. | |
| 74.25 | Message: always, to stand at the foot of the page (today under the opening line) | License: {license}. File built {day}. | Short quotations with their sources; copyright stays with each publisher. Collected {19 November 2026}. | |

**Kept as they are:** Show.

**Defined on this page, on pointing at the word:**

- watt-hour (Wh): what an average US home uses in three seconds
- kilowatt-hour (kWh): the unit on a home power bill; a thousand make one megawatt-hour
- megawatt-hour (MWh): one megawatt for one hour, about what a US home uses in five weeks
- terawatt-hour (TWh): one million megawatt-hours
- typical question: the median: half of all questions took more electricity, half took less
- AI model: a program that learned from large amounts of data, for example to write text
- training: the work of making a model, before anyone can ask it anything
- chips: the processors that do a model's work; the trade says GPU or accelerator
- PUE: power usage effectiveness: all a datacenter draws, divided by what its computers draw
- peer-reviewed: checked by other researchers before a journal or conference printed it

**Where the figure comes from:**

- 0.24, May 2025, from `site/data/ai_energy.json`. Google, Measuring the environmental impact of delivering AI at Google Scale, 21 August 2025, a paper by the company itself: the median text prompt to its Gemini apps, with the chips, the computers around them, idle machines and the datacenter's own use counted. Less than a second of a home: a US home uses 1.210 kW on average (docs/state/c1007/homes.py over site/data/states/us.json, twelve months to October 2026), so 0.336 watt-hours a second.

**To know:**

- What every reader would add: a column that says what was counted, the chips alone or the whole datacenter. The file has it for each figure (x_basis); today it shows only when one points at the number.
- The warning that most figures cannot be compared stands today behind a mark in the opening line; that line no longer has the words it hung on, so it should be a small line of its own under it.
- OpenAI's figure, 0.34 watt-hours a query, stands in a blog post by its chief executive that does not say what was counted. The line uses Google's, which does.
- Google's paper is its own and was not peer-reviewed when we read it; the line says it is Google's own measurement.
- The first choices of the list need new names in the code: the page builds them from the data file's words.
- The picture of a US home in the meaning of a watt-hour is ours, worked out from EIA's figure for homes. No figure in the table is converted.

**What its last readers took it for:**

- The venture partner, who would click: It collects the electricity numbers that AI companies and academics have published (per question, per model trained, per company per year), each with its source, so you can check who said it and what they counted.
- The graduate student, who would click: It collects the numbers that AI companies and outside researchers have published on how much electricity AI takes, from one question up to a company's whole year, and shows each with the quotation and source it came from instead of offering an estimate of its own.
- The grid engineer, who would click: A sourced list of the numbers AI companies and researchers have published on AI's electricity use, per question, per model trained or per company-year, each quoted and traced to the page it came from.
