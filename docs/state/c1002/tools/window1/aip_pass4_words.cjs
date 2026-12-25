// chain 1002, session 44110: the words of AI power after its fourth read
const fs = require("fs"), p = "site/data/thesis/on-site-power-for-ai-datacenters.pages.json", j = JSON.parse(fs.readFileSync(p, "utf8"));
const need = (ok, what) => { if (!ok) throw new Error("not as expected: " + what); };
const swap = (o, k, a, b) => { need(typeof o[k] === "string" && o[k].split(a).length === 2, k + " / " + a.slice(0, 50)); o[k] = o[k].replace(a, () => b); };
// the front page: both halves of its headline drawn, and the two plants told apart
j.niche.head = "An Ohio gas plant rests on a buyer for ten years; a landlord without one needs a grid three to five years away";
swap(j.niche.deck, 1, "At one Ohio plant, signed payments return the cost 5.4 years after it opens, with an assumed tenth for running costs [S65, a]. A landlord with no such contract who orders now", "At one Ohio plant, with a pipeline of its own, signed payments return the cost 5.4 years after it opens, if a tenth goes on running it [S65, a]. A landlord with no such contract who orders a plant now");
j.niche.years = { title: "The buyer's ten years at Socrates South, Ohio", unit: "Years from the day the plant opened, with a tenth of the payments spent on running it.", legend: [["grey", "Payments that return the cost"], ["red", "Payments that are the owner's return"]], paid: 5.4, of: 10, say: "Cost back after 5.4 years", source: "Five years of such payments would lose money, and seven would return 7 to 8 percent a year [S65, S285, a]." };
j.niche.one.unit = "Months. The first line is what one Texas utility took from first request to power. The bars count from the day a plant is ordered, for a site that needs no new pipeline.";
j.niche.one.legend[1][1] = "The wait that pays, for a landlord's plant ordered now"; j.niche.one.legend[2][1] = "The same, ordered in June";
need(j.niche.one.rows[4][0].startsWith("One large order"), "row 5"); j.niche.one.rows.splice(4, 1);
swap(j.niche.one, "source", "building times [S190, S596, S565]; our sums [a], at 10 percent a year on a 15-year lease.", "building times [S190, S596]; our sums [a], at 10 percent a year on a 15-year lease. Red and gray take the plant as worth nothing when the grid arrives. With a new pipeline the wait is far longer, and time for an air permit is not counted.");
// afterwards: the headline takes only the sales of a known size
const e = j.exit; e.head = "Machines of a known size cost their buyers USD 0.75 to 0.98 million a megawatt, and none came from a site that had just got its grid";
e.deck = "For two more sales the seller gives only a smallest size, so their 0.82 and 1.73 are at most. Two whole firms changed hands at 0.24 and 1.76 [a]. What a bridge plant fetches on the day its site gets the grid is still a guess.";
e.legend = [["red", "Machines, their size known"], ["line", "Machines, at most: only a smallest size is given"], ["ring", "Asked, not sold"], ["grey", "A whole firm, with its plants"]];
const row = (s) => { const r = e.rows.find((q) => q[0].includes(s)); need(r, s); return r; };
const own = [row("Puerto Rico"), row("Hallador")]; own.forEach((r) => { r[3] = "red"; });
e.rows = [...own, row("Seven turbines"), row("Two turbines"), row("ReflowX"), row("Hut 8"), row("Kodiak")]; need(new Set(e.rows).size === 7, "seven sales");
e.fourteen.legend = [["ink", "Running"], ["grey", "Out of service"], ["pale", "In forced outage"]]; e.fourteen.rows[2][2] = "pale";
swap(j.compare.leave.text, 1, "or 1.4 to 1.9 million a megawatt [a].", "or 1.4 to 1.9 million a megawatt [a]. Machines whose size we know cost their buyers 0.75 to 0.98 [S587, S588, S662, a].");
// return: a condition said, and what the 1.9 is measured against
j.return.length.head = "With a tenth spent on running, the same payments return 7 to 8 percent over seven years and lose money over five";
swap(j.return.length.text, 0, "or 1.9 times if half the cost comes back [a].", "or 1.9 times if half the cost comes back at the end of either [a].");
// what is not signed or running is not black
j.sellers.slots.rows.forEach((r) => { need(r[3] === "ink", "a slot"); r[3] = "line"; }); j.sellers.size.rows.slice(2).forEach((r) => { r[2] = "grey"; });
// what runs: what is in service first, then what is not
const c = j.map.count.rows, by = (s, t) => { const r = c.find((q) => q[0].includes(s) && q[1].includes(t)); need(r, s + t); return r; };
j.map.count.rows = [by("Cleanview", ""), by("federal census", ""), by("Global", "under construction"), by("Global", "all in"), by("Integrity", "")];
// promises: the rule for "kept"
swap(j.trends, "deck", "Each is judged by the first date its own firm gave.", "Each is judged by the first date its own firm gave, and kept means in service by then on the owner's word, even if not yet at full power.");
// not known: a headline that outlasts the week, and two Texas dates that stood only on Rules
const u = j.unknown; u.head = "Texas answers the landlord's question on 8 October 2027; the owner's and the young firm's have no date";
const k19 = u.of.findIndex((q) => q.from === "2027-01-19"); need(k19 > 0, "19 January");
u.of.splice(k19 + 1, 0, { from: "2027-01-29", to: "2027-01-29", when: "29 January 2027", text: "The last day to withdraw or shrink a load in Texas' first study [S11]", kind: "court" });
u.of.splice(k19, 0, { from: "2027-01-12", to: "2027-01-12", when: "12 January 2027", text: "The Texas legislature opens, with a bill filed to bar large datacenters' permits and service for two years [S476, S461]", kind: "court" });
need(u.parts[1][1] === 5, "five by April"); u.parts[1][1] = 7;
// companies: a turbine whose one order ended is not sold
const g = j.startups.rungs, sold = g.find((q) => q[0].startsWith("Sold")), proto = g.find((q) => q[0] === "Prototype"), b = sold[2].findIndex((q) => q[0] === "Boom"); need(b >= 0, "Boom");
proto[2].unshift(...sold[2].splice(b, 1)); sold[1] -= 1; proto[1] += 1; need(sold[1] === sold[2].length && proto[1] === proto[2].length, "rungs");
// investors and beliefs: which are ours, and which case each red belief breaks
j.investors.unit = j.investors.unit + " Names in gray are not among our 34."; j.believe.breaks = { P1: "Breaks the landlord's case", P2: "Breaks the owner's case", Y2: "Breaks the young firm's case" };
fs.writeFileSync(p, JSON.stringify(j, null, 1) + "\n"); console.log("words done");
