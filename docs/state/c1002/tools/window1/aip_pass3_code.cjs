// Chain 1002, session 44109: the drawings of the AI power pages after their third read. Run once, from the repository's root.
const fs = require("fs"), A = "site/components/thesis/paper/aip/"; let bad = 0; const out = {};
const get = (p) => (out[p] ??= fs.readFileSync(p, "utf8").replace(/\r\n/g, "\n"));
const edit = (p, list) => { for (const [a, b] of list) { const s = get(p), k = s.split(a).length - 1; if (k !== 1) { bad += 1; console.log("!!", p.split("/").pop(), k, a.slice(0, 120)); continue; } out[p] = s.replace(a, () => b); } };
const add = (p, css) => { out[p] = get(p).trimEnd() + "\n" + css; };

edit(A + "Parts.tsx", [
  [`"dash" | "ink-line"`, `"dash" | "firm" | "ink-line"`],
  [`rules = axis.mark ? [axis.mark].flat() : [], many = rules.length > 1;`, `rules = axis.mark ? [axis.mark].flat() : [], /* a rule's words stand on a line of their own, over the axis's numbers */ many = rules.some((m) => m.say !== "");`],
]);
edit(A + "PagesA.tsx", [
  [`.map((y) => ({ v: 12 * y, say: y }))`, `.map((y) => ({ v: 12 * y, say: 12 * y }))`],
  [`<div key={r.who} className="a-sold-row" data-lead={r.c === "red" ? 1 : undefined}>`, `<div key={r.who} className="a-sold-row" data-lead={r.c === "red-line" ? 1 : undefined}>`],
  [`<Plate id="slots" title={s.title} unit={s.unit} colors={s} source`, `<Plate id="slots" title={s.title} unit={s.unit} source`],
  [`      {of.map(([name, mw, lo, hi, t]) => (
        <div key={name} className="a-deal">`, `      {of.map(([name, mw, lo, hi, t], i) => (
        <div key={name} className="a-deal">{i % 3 ? null : <p className="a-deal-ticks near" aria-hidden="true">{MONTHS.map((v) => <span key={v} className="fig" style={{ left: pc((100 * v) / TOP) }}>{v}</span>)}</p>}`],
  [`{span(lo, hi)}<span className="near"> months</span></span></div>`, `{span(lo, hi)}</span></div>`],
  [`<Band><div className="cols c-66 ruled">{q.text.map(([head, text]) => <Story key={head} head={head} text={text} />)}</div></Band>`, `<Band><div className="cols c-66 ruled">{q.text.map(([head, text]) => <Story key={head} small head={head} text={text} />)}</div></Band>`],
]);
edit(A + "PagesB.tsx", [
  [`      <Plate id="count" head title={c.title}`, `      <Plate id="ten" head title={m.ten.title}>
        <div className="b-ten">{[[groups[0][2].length, "ink", m.ten.runs] as const, [groups[1][2].length, "ink-line", m.ten.part] as const].map(([k, mark, say]) => <div key={say}><Squares size={34} label={\`\${k} sites \${say}\`} of={[{ n: k, c: mark }]} /><p><b>{k}</b>{say}</p></div>)}</div>
      </Plate>
      <Plate id="count" title={c.title}`],
  [`mark !== "dash" || PLANNED.has(site) ? mark : "line"`, `mark !== "dash" || PLANNED.has(site) ? mark : "firm"`],
  [`ticks: at([0, 25, 50, 75, 100, 125])`, `ticks: at([0, 25, 50, 75, 100, 125]).map((t) => ({ ...t, sm: t.v % 50 ? "" : t.say }))`],
  [`<div className="cols c-66 ruled"><Story head={r.price.head} text={r.price.text} /><Story head={r.told.head} text={r.told.text} /></div>`, `<div className="cols c-66 ruled"><Story small head={r.price.head} text={r.price.text} /><Story small head={r.told.head} text={r.told.text} /></div>`],
  [`axis={{ lo: 0, hi: 12, ticks: at([0, 2, 4, 6, 8, 10, 12], "%") }}`, `axis={{ lo: 0, hi: 16, ticks: at([0, 4, 8, 12, 16], "%") }}`],
]);
edit(A + "PagesB.tsx", [[`/* the headline is about a tenth and a quarter: the case with nothing for running is no part of it */ c: i === 0 && name === "nothing" ? "red-line" : r.legend[i][0]`, `c: r.legend[i][0]`]]);
edit(A + "PagesC.tsx", [
  [`<div className="cols ruled c-66">{c.said.map(([head, text]) => <Story key={head} head={head}`, `<div className="cols ruled c-66">{c.said.map(([head, text]) => <Story key={head} small head={head}`],
  [`<div className="cols ruled c-66">{e.text.map(([head, text]) => <Story key={head} head={head}`, `<div className="cols ruled c-66">{e.text.map(([head, text]) => <Story key={head} small head={head}`],
  [`parts: [{ v: cost, c: "line" }], say: n(cost) }`, `parts: [{ v: cost, c: "grey" }], say: n(cost) }`],
  [`<b>{say}</b><span><T s={text} /></span></p>`, `<b>{say}<span className="near"> {iso.slice(0, 4)}</span></b><span><T s={text} /></span></p>`],
  [`[k21.rest, rest, "grey"] as const].map(([name, v, c])`, `[k21.rest, rest, "pale"] as const].map(([name, v, c])`],
  [`{v > 500 ? <span className="rng-inside">{name.split(" ")[0] === "The" ? k21.rest : name.split(/[ ,]/)[0]} <span className="fig">{n(v)}</span></span> : null}</i>`, `<span className={v > 500 ? "rng-inside" : "rng-inside far c-slim"}>{name.split(" ")[0] === "The" ? k21.rest : name.split(/[ ,]/)[0]}</span></i>`],
  [`<Band><Plate id="money" head title={c.title}`, `<Band><Wide head={c.deal.head} text={c.deal.text} /><Plate id="money" title={c.title}`],
  [`        <div className="c-kinds">
          <section><h3 className="smallhead">{k21.others}</h3>`, `        <div className="c-kinds">{/* debt under the young companies, orders under the whole firms: the two columns then end near one another */}
          <section><h3 className="smallhead">{k21.others}</h3>`],
  [`(<section key={kind}>`.replace("(<", "(\n            <"), `(\n            <section key={kind} style={{ order: k === 1 ? 1 : 2 }} data-side={k === 1 ? undefined : 1}>`],
  [`lanes: [{ lo: 0, hi: v, c: mark, say: printed ?? n(v) }] });`, `lead: mark === "red", lanes: [{ lo: 0, hi: v, c: mark, say: printed ?? n(v) }] });`],
]);
edit(A + "PagesD.tsx", [
  [`(c ? <T key={k} s={c} /> : "")`, `(c ? <T key={k} s={c} /> : k === 1 ? <span key={k} className="note">none named</span> : "")`],
  [`as unknown as [string, string, number, string, string, string][], top`, `as unknown as [string, string, number, string, string][], top`],
  [`rows={rounds.map(([name, round, v, led, proven, still]) => [<Fragment key="n">{named(name)}</Fragment>,`, `rows={rounds.map(([name, round, v, led, src]) => [<Fragment key="n">{named(name)} <T s={src} /></Fragment>,`],
  [`, <T key="l" s={led} />, <T key="p" s={proven} />, <T key="s" s={still} />])} />`, `, <T key="l" s={led} />])} />`],
  [`<Ledger cap={e.title} cols={e.cols} say={[3, 5]}`, `<Ledger cap={e.title} cols={e.cols} say={[3]}`],
  [`data-lead={who === "Meta" ? 1 : undefined}`, `data-lead={b.head.includes(who) ? 1 : undefined}`],
  [`<div className="cols ruled c-66">{b.text.map(([head, text]) => <Story key={head} head={head}`, `<div className="cols ruled c-66">{b.text.map(([head, text]) => <Story key={head} small head={head}`],
]);
edit(A + "PagesE.tsx", [
  [`<Band><Wide head={u.shut.head} text={u.shut.text} /></Band>`, `<Band><h2 className="head">{u.close.head}</h2><div className="cols c-444 ruled e-close">{u.close.of.map(([who, text]) => <div key={who}><h3 className="smallhead">{who}</h3><p className="e-last"><T s={text} /></p></div>)}</div></Band>`],
]);
edit("site/components/thesis/paper/Pages.tsx", [
  [`w: { sources: { head: string; deck?: string } } }) {`, `w: { sources: { head: string; deck?: string; /** what a reader should know was not opened */ shut?: { head: string; text: string[] } } } }) {`],
  [`      <Opening head={w.sources.head} deck={w.sources.deck} />\n`, `      <Opening head={w.sources.head} deck={w.sources.deck} />\n      {w.sources.shut ? <Wide head={w.sources.shut.head} text={w.sources.shut.text} /> : null}\n`],
]);
edit("site/app/thesis/on-site-power-for-ai-datacenters/page.tsx", [[`{ key: "sources", label: "Sources", body:`, `{ key: "sources", label: "Sources", head: w.sources.head, body:`]]);

add(A + "aip.css", `
/* the third read's mends (session 44109) */
.np :is(.rng-bar, .rng-part, .sqs i, .sw, .mini i, .d-in i, .marks i)[data-c="firm"], .np .marks [data-mark="firm"] { background: var(--pale); border: 1px solid var(--ink); box-sizing: border-box; }
.np .rng-in > u.rng-mark { z-index: 2; box-shadow: 0 0 0 1px #FFFFFF; } .np .rng-in > .rng-lane { z-index: 1; } .np .rng-say { z-index: 3; }
.np :is(.answer b, .c-median, .c-five .fig, .a-step .fig, .e-when .fig) { font-family: var(--font-sans); font-variant-numeric: lining-nums tabular-nums; letter-spacing: -0.03em; }
.np .belief.five.heads { border-top-width: 1px; font-weight: 400; color: var(--grey); font-size: 13px; }
.np .turn a.next:has(.next-says) { text-decoration: none; }
`);
add(A + "a.css", `
/* the third read's mends (session 44109) */
.np .a-deal > .a-deal-ticks.near { grid-column: 1 / -1; } @media (max-width: 899px) { .np .a-deal > .a-deal-ticks.near { display: block; order: -1; margin-right: 84px; height: 16px; font-size: 12.5px; color: var(--grey); } }
@media (min-width: 900px) { .np .a-deal > .a-deal-ticks.near { display: none; } }
`);
add(A + "b.css", `
/* the third read's mends (session 44109): the ten sites, before anybody's count of gigawatts */
.np .b-ten { display: flex; flex-wrap: wrap; gap: 14px 44px; padding: 8px 0 26px; } .np .b-ten p + p { font-size: 15px; margin-top: 8px; } .np .b-ten p b { font-size: 26px; font-weight: 400; letter-spacing: -0.03em; margin-right: 8px; } .np .b-ten + * { margin-top: 0; }
@media (max-width: 899px) { .np .b-ten .sqs { --sq: 26px !important; } }
`);
add(A + "c.css", `
/* the third read's mends (session 44109) */
@media (min-width: 900px) { .np .c-axis { height: 34px; } .np .c-axis span { padding-bottom: 13px; } .np .c-deals .c-track { top: 3px; } .np .c-kinds { display: block; columns: 2; column-gap: 44px; } .np .c-kinds > section { break-inside: avoid; margin-bottom: 30px; } }
.np .c-count [data-c="pale"] { background: var(--pale); } .np .c-count .c-slim { font-size: 12.5px; left: 5px; } .np .c-count .rng-inside { font-weight: 600; }
@media (max-width: 899px) { .np .c-deals td:has(+ .c-shut) { display: inline; } }
`);
add(A + "e.css", `
/* the last word (session 44109) */
.np .e-close { margin-top: 18px; } .np .e-last { font-family: var(--font-serif); font-size: 19px; line-height: 1.42; margin-top: 8px; }
`);
if (bad) { console.log("nothing written"); process.exitCode = 1; } else { for (const [p, s] of Object.entries(out)) fs.writeFileSync(p, s); console.log("written", Object.keys(out).length); }
