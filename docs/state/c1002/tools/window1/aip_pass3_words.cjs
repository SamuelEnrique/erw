// Chain 1002, session 44109: the words of the AI power pages after their third read (docs/reviews/design-2026-12-24/readers/a3_*.md).
// Run once, from the repository's root. Each old text must stand exactly as often as said, or nothing is written.
const fs = require("fs"), P = "site/data/thesis/on-site-power-for-ai-datacenters.pages.json";
const raw = fs.readFileSync(P, "utf8"), eol = raw.includes("\r\n") ? "\r\n" : "\n"; let j = JSON.parse(raw), bad = 0;
const all = (v, f) => (typeof v === "string" ? f(v) : Array.isArray(v) ? v.map((q) => all(q, f)) : v && typeof v === "object" ? Object.fromEntries(Object.entries(v).map(([a, q]) => [a, a === "about" ? q : all(q, f)])) : v);
const g = (a, b, times = 1) => { let n = 0; j = all(j, (s) => (s.includes(a) ? ((n += s.split(a).length - 1), s.split(a).join(b)) : s)); if (n !== times) { bad += 1; console.log(`!! ${n} times, not ${times}: ${a}`); } };

// the first page: one sentence a reader can say aloud, one unit in the drawing, and the two numbers joined
j.niche.head = "A gas plant beside an AI datacenter needs a buyer for ten years, or a grid still three to five years away";
g("At the one Texas utility we could measure the median wait was 22.6 months [T5, a].", "At the one Texas utility we could measure the median wait was 22.6 months, so there the grid would have come first [T5, a].");
g("Years along the top, months beside each mark. The first line is what one Texas utility took from first request to power. The bars count", "Months. The first line is what one Texas utility took from first request to power. The bars count");
g("on a site that needs no new pipeline.", "on a site that needs no new pipeline; with one the wait is far longer.");
g("The same, for two other orders", "The wait that pays, for two other orders");
g("It sets out a case and its tests, and does not say whether to invest.", "It sets out a case and its tests, and does not say whether to invest. Nothing in it is legal advice or a forecast.");
j.niche.marks = "A T before a number marks a table of data. Where only the press reported something, we say so and give no figure.";

// the wait: one count in the headline, and the red bars are the headline's
j.wait.head = "Seven to 19 months of delay cost a seller of computing as much as a plant; for a landlord it takes 13 to 32";
g("How long a wait pays for that depends on who is waiting, and on what is lost.", "If the time is lost for good, 3 to 7 months are enough for the seller of computing. Add 24 months of building to the landlord's 13 to 32 and you have the first page's 37 to 56 [a].");
j.wait.legend = [["red", "The contract only starts later, counted at 10 percent a year"], ["grey", "The time is lost: chips stand idle, or rent is never paid"]];
j.wait.groups.forEach(([, of]) => { of.forEach((r) => { r[3] = r[3] === "red" ? "grey" : "red"; }); for (let i = 0; i < of.length; i += 2) [of[i], of[i + 1]] = [of[i + 1], of[i]]; });
g("the same, on a five-year contract", "a five-year contract that starts late", 2); g("the same, on a 15-year lease", "a 15-year lease that starts late");
g("about USD 8.6 million a megawatt of what", "lost for good: about USD 8.6 million a megawatt of what"); g("about 5.3 million; the chips' depreciation is left out", "lost for good: about USD 5.3 million; the chips' depreciation is left out"); g("USD 1.65 to 2.37 million a megawatt a year [", "lost for good: USD 1.65 to 2.37 million a megawatt a year [");

j.sellers.head = "Two sellers show about 990 MW unsold, and both are in talks; the others have sold most of what they have, or do not say";
j.sellers.rows.find((r) => r.who.startsWith("ProPetro")).c = "red-line"; j.sellers.legend = [["ink", "Promised to a customer"], ["red-line", "Left, with talks under way"], ["dash", "Ordered, and no customer named"]];
g("Solaris has 400 of its 3,600 left and is in talks over them [S38].", "Solaris has 400 of its 3,600 left [S38].");
j.sellers.slots.rows.forEach((r) => { r[3] = "ink"; }); j.sellers.slots.legend = [];
g("We counted the months from the month each deal was signed or announced [a].", "Our count [a].");

j.late.legend = [["ink", "The tenant"], ["red", "The landlord or the seller"], ["ring", "Not named, or blacked out"]];
g("A reading of public filings, not legal advice, and no sample of all leases.", "From public filings. These are the leases we could read, and no sample of all of them.");
g("USD million. A model, not a case.", "USD million, on a model site.");

j.map.ten = { title: "The ten sites", runs: "run", part: "run in part" };
j.map.legend.find((q) => q[0] === "line")[0] = "firm"; g("The largest shown running, at least 495 MW,", "The largest shown running, at least 495 MW in April 2026,");
g("In service in late July 2026, its owner says [S433, S65]", "In service in late July 2026, its owner says; about 139 of the 200 MW were at work on 31 August [S433, S65, S731]");
g("On 24 December 2026 none of the five had yet passed it: they moved it. Socrates North, one of the four, will probably miss its date this month. Only plants with a first and a later word on an open page are here, so this is no fair sample.", "None of the five had missed its first date by 24 December 2026; each has moved it. Only plants with a first and a later word on an open page are here, so this is no fair sample.");
g("Each covers the time its words allow.", "A bar is as long as the promise was vague."); g("which would be late.", "which would miss its date.");

g("Williams has not said what Argo costs, and we can only infer it", "Williams has not said what Argo costs");
g("The step from USD 0.60 million to about 1.5 is roughly the rest of the plant, which ProPetro's figure takes in [S231, S73, a].", "The machine is about USD 0.60 million a megawatt. The rest of the plant brings it to about 1.5 [S231, S73, a].");
g("two signed contracts cost more still", "two signed contracts cost more"); g("before fuel and usage charges", "before fuel and usage charges, which come on top");

j.return.rows = j.return.rows.filter((r) => r[0] !== "nothing"); g("so the three rows are assumptions. A worked illustration, not a forecast.", "so the two rows are assumptions.");
j.return.money.rows.push(["The owner of Socrates South, if running takes a tenth", 12.5, 14.6, "grey", "ten years, and nothing left [S65, a]"], ["The same owner, if running takes a quarter", 8, 10, "grey", "no more than Stonebriar asks [S65, S59, a]"]);
j.return.money.legend = [["ink", "Lenders, and partners with a capped share"], ["grey", "The owner's return, from the first drawing"]]; g("What outside money is paid", "What outside money is paid, beside what the owner earns");
g("The gap between these rates and an owner's return can be read", "If running takes a quarter of the payments, the owner earns no more than one of these lenders asks on another firm's machines. If it takes a tenth, the gap can be read");
g("Those are sums, not quoted prices.", "These are our sums and nobody's quoted price.");

j.compare.legend[1][0] = "red"; j.compare.marks[1] = ["red", "Signed years, leaving terms not disclosed"]; j.compare.rows[2][4] = "An affiliate of an investment-grade technology company"; j.compare.leave.legend[2][0] = "grey";
g("Where the leaving terms are filed they differ widely, from a word that says the contract cannot be cancelled to half of the revenue left.", "Where the leaving terms are filed they differ widely: one contract only says that it cannot be cancelled, others charge half or all of the revenue left.");

j.exit.head = "Machines have sold at USD 0.75 to 1.73 million a megawatt, and we found no sale from a site that had just got its grid";
j.exit.rows[0][3] = "grey"; j.exit.rows[5][3] = "grey"; j.exit.legend = [["ink", "Machines, paid or agreed"], ["line", "Machines, at most: the seller gives only a smallest size"], ["ring", "Asked, not sold"], ["grey", "A whole firm, with its plants"]];
g("The spread is sevenfold and no two sales are of the same thing [a].", "Two whole firms changed hands at 0.24 and 1.76, and no two sales are of the same thing [a].");
g("Some plants are to stay beside the grid, and what they may still do hangs on the permit and the wires", "What a plant may do after the grid comes depends on its permit"); g("The turbines that stayed run beside the grid, by a report of October 2026", "The turbines that stayed run beside the grid, a report of October 2026 says");

g("A reading of the rules, not legal advice.", "Our reading of the rules."); g("A reading of the texts, not legal advice; West Virginia's was read in the state's summary only.", "Our reading of the texts. West Virginia's was read in the state's summary only.");
g("the federal agency has not treated turbines so", "the federal agency has not applied this to turbines"); g("; that is inferred", "; that is our reading");
g("and nobody knows its form yet [S94].", "a law firm reports, and nobody knows its form yet [S94].");

g("The 21 come to USD 3.4 billion [a]. Five more sums, up to USD 6.3 billion together, are not counted: not all of the money is in, or some of it is debt or older [a].", "The 21 come to USD 3.4 billion [a]. Crusoe's unfinished round alone is 3.9 billion [S117]. It and four more are not counted: not all of the money is in, or some of it is debt or older.");
g("and a few whose page gives no month, sum or currency.", "Antares, which names no datacenter and whose 935 over two rounds holds some debt [S153, S20], and a few whose page gives no month, sum or currency.");
j.capital.deal = { head: "The largest deal bought a whole company: Alphabet paid USD 5.9 billion for Intersect", text: "Whole firms, projects, debt and orders for machines are kept apart from the rounds above [S228]." };
j.capital.parts[1][1][0][2] = "red"; g("In the Williams sale the partners' return is capped, and Williams' own picture has them repaid by year 11", "Williams' own picture has its partners repaid by year 11");
g("Blackstone and partners bring 59 percent", "In the Williams sale the partners' return is capped. Blackstone and partners bring 59 percent");

j.investors.head = "NVIDIA has put or promised money in nine companies around datacenter power, five of them among our 34";
g(" It also agreed to guarantee up to USD 105 billion on about half of SB Energy's Ohio leases, payable only if the tenant defaults [S76, S134].", "");
g("NVIDIA gets its shares in SB Energy only if that firm's public offering closes [S134].", "NVIDIA gets its shares in SB Energy only if that firm's public offering closes [S134]. It also agreed to guarantee up to USD 105 billion on about half of that firm's Ohio leases, payable only if the tenant defaults [S76, S134].");
g("Companies are counted, and not money.", "It says nothing of how much each put in."); g("Crusoe is where the most of them meet", "Six of the thirteen meet at Crusoe"); g("Six of the thirteen have backed Crusoe, which builds datacenters from the power up", "It builds datacenters from the power up");

j.first.price.head = "Nobody publishes a price for any of the cures"; g("We found no price for any of these services, and no count of their buyers.", "Two of the seven failures have a cost on record and a third has a model. We found no count of the buyers.");
g("Oracle; Vantage, by a complaint in court", "Oracle; Vantage, a complaint in court says"); g("Up to 5 GW, by an investor's page", "Up to 5 GW, an investor's page says"); g("Over 1 GW of its output reserved, by Vantage's release", "Over 1 GW of its output reserved, Vantage says"); g("USD 22 million, by a headline its page lists;", "USD 22 million, says a headline its page lists;"); g("Building its laboratory, by an Oxford college", "Building its laboratory, an Oxford college says");
j.startups.early.rows = j.startups.early.rows.map(([name, round, v, led, , still]) => [name, round, v, led, /\[[^\]]+\]/.exec(still)[0]]); j.startups.early.cols = j.startups.early.cols.slice(0, 4);
j.startups.early.text.push("Ten of the twelve stand in the tables above, with what each has shown. Two are only here. Beebop says that it has connected 1.8 GW, and names no datacenter among it [S540]. For Foresight Works we found one page, and no forecast of its checked against a date [S607].");
g("The order is by sum and is no ranking.", "In order of the sum.");

j.buyers.head = "Meta is behind the most plants here, and Microsoft has signed for the largest"; g("The others here mostly sign with a firm that owns it.", "The others mostly sign with a firm that owns it. The owners of Microsoft's have not yet decided to build, and two deals of over 1 GW name no buyer [S176, S34, S85].");
const firm = (v) => (Array.isArray(v) ? v.map(firm) : v === "line" ? "firm" : v); j.buyers.rows = firm(j.buyers.rows); j.buyers.legend = firm(j.buyers.legend);
g("The one who uses the power may leave sooner than the plant wears out", "The user can leave long before the plant wears out");

j.unknown.close = { head: "What would settle the three cases", of: [["For an owner", "Whether the buyers keep paying. That shows in each quarter's reports, and in what a buyer owes on the day the first one leaves."], ["For a landlord", "How much of its load the Texas study lets connect to the grid as it stands. The answer is due on 8 October 2027 [S11]."], ["For a young firm", "Whether makers, insurers and owners leave the work to a specialist. Nobody has set a date for that one."]] };
j.sources.shut = { head: "What we could not open", text: j.unknown.shut.text }; delete j.unknown.shut;
if (bad) { console.log("nothing written"); process.exitCode = 1; } else { fs.writeFileSync(P, JSON.stringify(j, null, 1).split("\n").join(eol) + (raw.endsWith("\n") ? eol : "")); console.log("written"); }
