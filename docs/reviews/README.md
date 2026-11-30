# How a review for Samuel is written (the standing form, from 29 November 2026)

Written by chain 795 (session 12000) on Samuel's words of 18 October and 28 November 2026: a session decides anything that can be undone and logs it; only what cannot be undone waits for him. The first page in this form is [`for-samuel-2026-11-30.md`](https://github.com/SamuelEnrique/erw/blob/main/docs/reviews/for-samuel-2026-11-30.md), with its list [`rulings-decided-2026-11-29.md`](https://github.com/SamuelEnrique/erw/blob/main/docs/reviews/rulings-decided-2026-11-29.md). Every later chain follows this file.

## Two files, never one

- **The machine's list** (`docs/reviews/rulings-decided-<date>.md`): every open question that can be undone, decided and logged. One line each, in plain words: the question; the decision; the reason in one sentence, naming the step of the order that settled it; the figure today and after; the branch; how to undo it. The counts at the top.
- **Samuel's page** (`docs/reviews/for-samuel-<date>.md`): at most ten items and at most fifteen minutes. Nothing else is asked of him that day.

## What the machine decides

Anything undone by reverting one branch: a figure's definition, a default, a label, an order, a window of dates, which of two published figures a page follows, a menu place.

## What only Samuel decides

- anything that opens a page to visitors, or touches `site/lib/release.ts`;
- anything that spends money or calls a model;
- a license, or a hold on a publisher's data;
- the words of `/terms` and `/privacy`;
- approving a finding, or signing a method note;
- his own voice: a caption, a post, a title he has said is his;
- deleting data that cannot be rebuilt;
- a brand decision.

A question he has already ruled, or put off, is not asked again. It is counted as ruled, or as put off.

## The order that decides

1. A standing ruling of Samuel's that covers it.
2. The publisher's own figure or practice.
3. What the tool's own method note says it does.
4. What a hostile expert in that field would accept.
5. Where the evidence does not settle it, the page stays as it is today.

One agent argues for the change and one for the page as it is, each in five lines at most, from the evidence only; then the order is applied. An agent that saw none of the argument reads the decided batch cold. A decision it would overturn is argued once more. If it stays split, it goes to Samuel's page and is not forced.

## How Samuel's page is written

- **Above the items, five lines:** how many the machine decided, how many landed, how many wait and for what, where the full list is by its full address, how to undo any one.
- **Each item is a yes or a no,** in this shape: one sentence of what it is; what yes does; what no does; what the machine would choose and why, in one line; a picture, or the two figures.
- **At most ten items.** The ones that matter most. The rest are one closing line with their count and the default each keeps.
- **At the foot, one template to paste to Claude in chat:** as many blanks as items, each yes or no.
- **Plain words.** No item code without its meaning. No line to read twice. Full addresses (`https://erw-flame.vercel.app/...`, `https://github.com/SamuelEnrique/erw/blob/main/...`). Short bullets. No em dash.
- **Timed** before it is pushed: the words at 200 a minute plus one minute an item. Over fifteen minutes, items leave it.

## How a decision is carried out

- The chosen branches of one tool go on one branch, each with its own merge commit, so that one commit undoes one decision.
- The tool's tests run before the landing is requested, and one row a tool goes in the machine's landing request file.
- A tool under a freeze is decided and listed, and its landing is not requested until the freeze ends.
- The list is brought up to date as rows land: the commit that landed each, and the commit that undoes it.
