// Chain 1002, session 44108: the words of the AI power pages after their second read (docs/reviews/design-2026-12-24/readers/a2_*.md).
// Run once, from the repository's root. Each old text must stand exactly as often as said, or nothing is written.
const fs = require("fs"), P = "site/data/thesis/on-site-power-for-ai-datacenters.pages.json";
const raw = fs.readFileSync(P, "utf8"), eol = raw.includes("\r\n") ? "\r\n" : "\n"; let j = JSON.parse(raw), bad = 0;
const all = (v, f, k) => (typeof v === "string" ? f(v) : Array.isArray(v) ? v.map((q) => all(q, f)) : v && typeof v === "object" ? Object.fromEntries(Object.entries(v).map(([a, q]) => [a, a === "about" ? q : all(q, f)])) : v);
const g = (a, b, times = 1) => { let n = 0; j = all(j, (s) => (s.includes(a) ? ((n += s.split(a).length - 1), s.split(a).join(b)) : s)); if (n !== times) { bad += 1; console.log(`!! ${n} times, not ${times}: ${a}`); } };

// the first page: the case a landlord can order today leads, and what the drawing takes for granted is said
g("earns back its cost on a long contract, or when the grid is more than two years away", "earns back its cost on a ten-year contract, or, ordered now, if the grid is three to five years away");
g("A landlord with no such contract needs the grid to be 25 to 50 months away on the day small engines, which take 12 to 18 months to build, are ordered [S190, a].", "A landlord with no such contract who orders now needs the grid to be 37 to 56 months away, on a site that already has gas [S596, a]. In June, when small engines still took 12 to 18 months, it was 25 to 50 [S190, a]. At the one Texas utility we could measure the median wait was 22.6 months [T5, a].");
const N = j.niche, R = N.one.rows; R.splice(1, 0, R.splice(3, 1)[0]);
R.forEach((r) => { if (r[0].startsWith("Small engines") || r[0].startsWith("One large")) r[3] = "grey"; });
R[2][0] = "Ordered in June, built in 12 to 18 months"; R[2][4] = "Small engines, on the maker's word of June 2026 [S190, a]"; R[3][0] = "The June order, if half its cost comes back"; R[1][0] = "Ordered now, built in 24 months";
N.one.legend = [["dot", "The grid, as measured"], ["red", "The wait that pays, for a landlord's plant ordered now"], ["grey", "The same, for two other orders"], ["red-line", "With half the plant's cost coming back"]];
N.one.unit = "Years along the top, months beside each mark. The first line is what one Texas utility took from first request to power. The bars count from the day the plant is ordered, on a site that needs no new pipeline. The red and gray ones take the plant as worth nothing when the grid arrives.";
g("two were kept or beaten and five are late", "two were kept or beaten and five have been put back");
N.why.legend = [["dot", "Done"], ["ring", "Due"]];
N.draft = ["This is a draft.", N.draft.replace("This is a draft. ", "")];

g("A seller of computing loses the price of a plant in three to seven months of delay, a landlord in 10 to 21", "Three to seven months of delay cost a seller of computing as much as a plant; for a landlord it takes 13 to 32 months");
g("The lease is taken as kept. It only starts later", "We assume the tenant keeps the lease. It only starts later");
g("One early seller's filings show over 500 MW unsold;", "One seller's filings show about 590 MW unsold;");
j.sellers.deals.unit += " A ring is one month; a bar runs from the first month to the last.";
g("Our count of months [a].", "We counted the months from the month each deal was signed or announced [a].");
g("No excuse; only an industry-wide shortage of chips is", "The date stands. Only an industry-wide shortage of chips excuses a delay");

g("Cleanview, a seller of the count", "Cleanview, which sells the tracker");
g("the same, being developed, those under construction included", "all in development, with those being built");
g("The figures are set side by side here and make no total.", "Do not add them up.");
g("For the ten sites we mostly have", "Equinix's 19 datacenters count as one of the ten. For most we have only");
g("gas, permitted; no buyer named", "gas, permitted; no buyer named. The developer plans first power in the first quarter of 2027"); g("The developer, Pacifico [S249]", "The developer, Pacifico [S249, S250]");
j.map.far = { head: "The largest plants are not yet built", text: "The largest shown running, at least 495 MW, is about a fifteenth of the largest one permitted [a]." };

g("two were kept or beaten, five are late, and four are not yet due", "two were kept or beaten, five have been put back, and four still stand");
g("Each is judged by the first date its own firm gave. Only plants with a first and a later word on an open page are here, so this is no fair sample. One of the four, Socrates North, will probably miss its date this month.", "Each is judged by the first date its own firm gave. On 24 December 2026 none of the five had yet passed it: they moved it. Socrates North, one of the four, will probably miss its date this month. Only plants with a first and a later word on an open page are here, so this is no fair sample.");
g("6 to 12 months late [", "Put back by 6 to 12 months ["); g("Up to 6 months late, before any pause", "Put back by up to 6 months, before any pause"); g("12 months late, and smaller", "Put back by 12 months, and smaller"); g("2 years late [", "Put back by 2 years [");
j.trends.legend = [["pale", "First date given"], ["ink", "Done"], ["line", "Latest date, still ahead"], ["red", "Latest date, put back"]];
g("The pale bar is the first promise, the dark one the latest.", "The pale bar is the first promise, the one under it the latest.");
g("Five of eleven promises are late", "Five of eleven promises have been put back");

g("they fall into line, and the one fuel cell plant costs most", "they fall into line. All three prices with a pipeline are Williams', and the one fuel cell plant costs most");
g("An engine plant's power costs about what Texas industry pays the grid, and one signed contract costs more before its fuel", "By our sums power from engines costs about what Texas industry pays the grid or a little more, and two signed contracts cost more still");
j.cost.mwh.rows.forEach((r) => { r[3] = { ink: "grey", grey: "pale", line: "dot" }[r[3]] ?? r[3]; });
j.cost.mwh.legend = [["dot", "The grid, delivered"], ["red", "A signed contract, before gas"], ["grey", "Our sum, before gas"], ["pale", "Our sum, with gas at the price of July 2026 or the year's mean"]];
g("Our division of the sum by the megawatts [a].", "We divided each price by the plant's megawatts [a]."); g("Our division [a].", "We divided each price by the megawatts it bought [a].");

j.return.rows.push(j.return.rows.shift());
g("Others state it as time.", "Others give the years until the money is back.");
g("The buyer pays USD 61 to 85 a kilowatt-month, and buys the fuel on top", "The buyer pays USD 61 to 85 a month for each kilowatt, and buys the fuel on top");
g("a fee of half the revenue left is the difference between a loss and a profit", "a fee of half the revenue left decides whether the owner gets its money back");
g("With it the owner is whole, and still has them.", "With it the owner has its cost back, and still has the machines.");
j.compare.marks = [["ink", "Signed years, leaving terms filed"], ["grey", "Signed years, terms not disclosed"], j.compare.legend[2]];
g("310 MW for 75.4;", "310 MW for USD 75.4 million;"); g("about 460 MW for 350; then with about 100 for", "about 460 MW for USD 350 million; then with about 100 more for"); g("over 200 MW for 163.0;", "over 200 MW for USD 163 million;"); g("over 66 MW for 114.0;", "over 66 MW for USD 114 million;"); g("384 MW for about 675;", "384 MW for about USD 675 million;"); g("asking 50.88 [", "asking USD 50.88 million [");
g("Customers may use them only until the grid comes, or as backup after, and returns could then fall short", "Liberty warns investors that customers may use them only until the grid comes, or as backup after, and that returns could then fall short"); g("The last is a warning to investors.", "");
j.exit.worth.colors = ["grey", "line", "red-line", "line"];
g("Six of fifteen states read let another firm own the plant beside the datacenter", "Of the fifteen states we read, six let another firm own the plant beside the datacenter");

g("Young firms closed 21 rounds worth USD 3.4 billion in the year, and five of them took 77 percent", "Five of 21 rounds took 77 percent of the money that young firms closed in the year");
g("We count a round when the firm, a backer, a law firm or a founder's college gives its sum and month [a]. Larger sums went to whole firms, to projects, to debt and to machines, and those are kept apart here.", "The 21 come to USD 3.4 billion [a]. Five more sums, up to USD 6.3 billion together, are not counted: not all of the money is in, or some of it is debt or older [a]. We count a round when the firm, a backer, a law firm or a founder's college gives its sum and month.");
Object.assign(j.capital, { legend: [["ink", "Closed, sold or bought"], ["line", "Not all paid, or partly debt"]] });
j.capital.count.others = "Young companies, not in the count"; j.capital.count.restNote = "each at USD 150 million or less";
g("NVIDIA has put or promised money in nine of these companies, and twelve other investors have backed three or more", "NVIDIA has put or promised money in nine of these companies");
g("NVIDIA sells the chips that wait for the power, and it backs", "Twelve other investors have backed three or more. NVIDIA sells the chips that wait for the power, and it backs");

g("No company in it if", "What would kill the idea"); g("and what would leave no company in each", "and what would kill each idea");
g("The last two columns are our reading, and the last argues against the idea.", "What was not found, and what would kill the idea, are our own judgment.");
g("Three of the seven failures have a known cost, and none of the cures has a published price", "Two of the seven failures have a cost on record and a third has a model, and none of the cures has a published price");
g("seven show something of theirs at work in a datacenter, and seven have no more than a prototype or a plan", "seven show something of theirs at work in a datacenter");
const none = j.startups.rungs.flatMap((r) => r[2]).filter((q) => !q[2]).length; console.log("name no customer:", none);
g("A private firm is here if its last round, published openly, is below USD 50 million, a line drawn here, and it is not about to list [a].", "We took private firms whose last published round was under USD 50 million and that are not about to go public. The limit is ours [a].");
g("Speed is what is bought", "Buyers are paying for speed"); g("by a complaint in court [S68]", "a complaint in court says [S68]");

g("The grid stays two years away or more", "The grid stays over two years away, or over three for a plant ordered now");
g("Puerto Rico's 14 cost 0.75 [", "Puerto Rico's 14 used turbines cost USD 0.75 million a megawatt [");
g("The rows in red are the ones that break each case.", "The beliefs in red are the ones that break each case.");
g("Six answers are due by 1 January 2027, and the one that weighs most in Texas on 8 October", "Six answers are due by 1 January 2027. The one that matters most comes from Texas on 8 October 2027");
j.unknown.unit = "In order. A \"by\" date is the last day given."; j.unknown.parts = [["By 1 January 2027", 6], ["By the middle of April 2027", 5], ["Middle of 2027", 2], ["From October 2027", 3]];
j.unknown.gave.rows[1] = ["The buyer's name", 8]; j.unknown.gave.rows[2] = ["Any word at all of who the buyer is", 3];
g("Pages that could not be read", "Some sites are closed to software, and we left them closed");
if (none !== 17) console.log("check the count of firms that name no customer");
j.startups.none = none === 17 ? "Half of the 34 name no customer." : "";
j.wait.grid.legend.forEach((q) => { if (q[0] === "ink") q[0] = "dot"; });
if (bad) { console.log("nothing written"); process.exitCode = 1; } else { fs.writeFileSync(P, JSON.stringify(j, null, 1).split("\n").join(eol) + (raw.endsWith("\n") ? eol : "")); console.log("written"); }
