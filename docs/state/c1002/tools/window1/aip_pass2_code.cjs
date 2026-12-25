// Chain 1002, session 44108: the drawings of the AI power pages after their second read. Run once, from the repository's root.
const fs = require("fs"), A = "site/components/thesis/paper/aip/"; let bad = 0; const out = {};
const get = (p) => (out[p] ??= fs.readFileSync(p, "utf8").replace(/\r\n/g, "\n"));
const edit = (p, list) => { for (const [a, b] of list) { const s = get(p), k = s.split(a).length - 1; if (k !== 1) { bad += 1; console.log("!!", p.split("/").pop(), k, a.slice(0, 110)); continue; } out[p] = s.replace(a, () => b); } };
const add = (p, css) => { out[p] = get(p).trimEnd() + "\n" + css; };

edit(A + "PagesA.tsx", [
  [`say: y === 7 ? "7 years" : y }))`, `say: y }))`],
  [`<p className="body drafted">{q.draft}</p>`, `<p className="body drafted a-draft"><b>{q.draft[0]}</b> {q.draft[1]}</p>`],
  [`colors={{ legend: q.grid.legend.map(([c, say]) => [c === "ink" ? "dot" : c, say]) }}`, `colors={q.grid}`],
  [`<span>{cols[0]}</span><span>{cols[1]}</span><span>{cols[2]}</span><span>{cols[3]}</span><span /><span>{cols[4]}</span></div>`, `<span>{cols[0]}</span><span>{cols[1]}</span><span className="a-deal-ticks">{MONTHS.map((v) => <span key={v} className="fig" style={{ left: pc((100 * v) / TOP) }}>{v}</span>)}</span><span>{cols[4]}</span></div>`],
  [`          <p className="a-deal-lo"><span className="a-only">{cols[2]} </span><span className="fig">{lo}</span></p>
          <p className="a-deal-hi"><span className="a-only">{cols[3]} </span><span className="fig">{hi}</span></p>
          <div className="a-deal-bar"><i className="rng-part" data-c="ink" data-bar={lo} style={{ width: pc((100 * lo) / top) }} />{hi > lo ? <i className="rng-part" data-c="line" data-bar={hi - lo} style={{ width: pc((100 * (hi - lo)) / top) }} /> : null}</div>`,
   `          <div className="a-deal-bar">{MONTHS.map((v) => <u key={v} style={{ left: pc((100 * v) / TOP) }} />)}{hi > lo ? <i className="rng-bar" data-c="line" data-bar={hi - lo} style={{ left: pc((100 * lo) / TOP), width: pc((100 * (hi - lo)) / TOP) }} /> : <i className="rng-pt" data-c="ring" style={{ left: pc((100 * lo) / TOP) }} />}<span className="fig" style={{ left: \`calc(\${pc((100 * hi) / TOP)} + 11px)\` }}>{span(lo, hi)}<span className="near"> months</span></span></div>`],
  [`  const top = Math.max(...of.map((r) => r[3]));\n  return (\n    <div className="a-deals rng"`, `  return (\n    <div className="a-deals rng"`],
  [`/** Months from the deal: filled to the first month it may be done, outlined to the last. */`, `/** Months from the deal, all of them plans: a ring for one month, an outlined bar from the first month to the last. */\nconst MONTHS = [0, 12, 24, 36, 48], TOP = 54;`],
  [`          <Ranges id="loss" names={190} room={76} h={64} axis={{ lo: 0, hi: 90, ticks: at([0, 30, 60, 90]) }}
            rows={owed.map(([name, lo, hi, c]) => ({ name, note: (z.legend.find((l) => l[0] === c)?.[1] ?? "").replace(name, "").replace(/^, /, "") || undefined, lead: c === "red", lanes: [{ lo: 0, hi, c, say: span(lo, hi), tick: lo === hi ? undefined : lo }] }))} />`,
   `          <Stacks id="loss" top={90} names={190} room={76} h={56} rows={owed.map(([name, lo, hi, c]) => ({ name, note: (z.legend.find((l) => l[0] === c)?.[1] ?? "").replace(name, "").replace(/^, /, "") || undefined, say: span(lo, hi), parts: hi > lo ? [{ v: lo, c }, { v: hi - lo, c: "line" }] : [{ v: hi, c }] }))} />`],
]);
edit(A + "PagesB.tsx", [
  [`const SAID: Record<string, string> = { kept: "Kept or beaten", late: "Late", due: "Not yet due" };`, `const SAID: Record<string, string> = { kept: "Kept or beaten", late: "Put back", due: "Still to come" };`],
  [`c={late ? "red" : "ink"} /></div>`, `c={late ? "red" : so === "due" ? "line" : "ink"} /></div>`],
  [`      <Band><Plate id="plants" head title={m.title}`, `      <Band><Wide head={m.far.head} text={m.far.text} /><Plate id="plants" title={m.title}`],
  [`mark: { v: texas[1], say: "" } }}`, `mark: { v: texas[1], say: \`Texas industry pays \${texas[1]}\` } }}`],
  [`c: r.legend[i][0], say: span(lo, hi) })) }))} />`, `/* the headline is about a tenth and a quarter: the case with nothing for running is no part of it */ c: i === 0 && name === "nothing" ? "red-line" : r.legend[i][0], say: span(lo, hi) })) }))} />`],
  [`<p className="b-len-name">{name}</p>`, `<p className="b-len-name">{/^\\d+ years$/.test(name) ? <>{parseInt(name, 10)}<span className="far"> years</span></> : name}</p>`],
]);
edit(A + "PagesC.tsx", [
  [`<span className="c-yrs-head">{c.cols[2]} + {c.cols[3].toLowerCase()}</span>`, `<span className="c-yrs-head">{c.cols[2]}, and those the customer may add</span>`],
  [`colors={{ legend: c.legend.slice(2) }}`, `colors={{ legend: c.marks }}`],
  [`{years === null ? <span className="c-track note">`, `{years === null ? <span className="c-track note c-none">`],
  ["{option ? ` + ${n(option)}` : \"\"}</span></span>}</td>", "{option ? ` + ${n(option)}` : \"\"}<span className=\"near\"> years</span></span></span>}</td>"],
  [`<td data-say="1" data-h={c.cols[5]} className="c-leaves"><T s={leaves} /></td>`, `{/^Not disclosed \\[[^\\]]+\\]$/.test(leaves) ? <td data-say="1" className="c-leaves c-shut"><span className="far">Not disclosed</span><T s={leaves.slice(13)} /></td> : <td data-say="1" data-h={c.cols[5]} className="c-leaves"><T s={leaves} /></td>}`],
  [`<div className="c-permits" data-scale="permits">{rows.map(`, `<div className="c-permits" data-scale="permits"><div className="c-permit c-permit-axis" aria-hidden="true"><p /><div className="c-permit-in">{[[0, "0"], [365, "1 year"], [730, "2 years"]].map(([v, say]) => <span key={say} style={{ left: x(Number(v)) }}>{say}</span>)}</div></div>{rows.map(`],
  [`<div className="c-permit-in"><span className="c-median fig"`, `<div className="c-permit-in">{[0, 365, 730].map((v) => <u key={v} style={{ left: x(v) }} />)}<span className="c-median fig"`],
  [`rows={v.rows.map(([name, lo, hi]) => ({ name, lead: name === "Half", lanes: [{ lo: Number(lo), hi: Number(hi), c: name === "Half" ? "red" : "ink", say:`, `rows={v.rows.map(([name, lo, hi], i) => ({ name, lead: name === "Half", lanes: [{ lo: Number(lo), hi: Number(hi), c: v.colors[i], say:`],
  [`      <Plate id="money" head title={c.title} unit={c.unit} colors={c} source={<Src s={c.source} />}>
        {/* the headline as one bar: the five in red, and what the other sixteen make together */}
        <div className="c-count" data-scale="count"><p className="plate-title">{k21.title}</p>`, `      <Plate id="count" head title={k21.title}>
        {/* the headline as one bar: the five in red, and what the other sixteen make together */}
        <div className="c-count" data-scale="count">`],
  [`{v > 500 ? <span className="rng-inside">{name.split(" ")[0] === "The" ? k21.rest : name.split(/[ ,]/)[0]} {n(v)}</span> : null}</i>)}</div>`, `{v > 500 ? <span className="rng-inside">{name.split(" ")[0] === "The" ? k21.rest : name.split(/[ ,]/)[0]} <span className="fig">{n(v)}</span></span> : null}</i>)}</div>`],
  [`<p><b>Sixteen, {Math.round((100 * rest) / k21.all)} percent</b></p></div></div>
        <div className="c-kinds">
          <section><h3 className="smallhead">{young[0]}</h3>
            <Ranges id="money-0" names={250} room={76} axis={scale} groups={[{ at: 6, say: k21.others }]}
              rows={[...inIt.map(row(true)), { name: k21.rest, note: "at 150 or less each", lanes: [{ lo: 0, hi: rest, c: "grey", say: n(rest) }] }, ...young[1].filter((q) => !five.has(q[0])).map(row(false))]} /></section>`, `<p><b>Sixteen, {Math.round((100 * rest) / k21.all)} percent</b></p></div>
          <ul className="c-five">{inIt.map(([name, v, , note]) => <li key={name}><b>{name}</b><span className="fig">{n(v)}</span><span className="note"><T s={note} /></span></li>)}<li data-rest="1"><b>{k21.rest}</b><span className="fig">{n(rest)}</span><span className="note">{k21.restNote}</span></li></ul></div>
      </Plate>
      <Band><Plate id="money" head title={c.title} unit={c.unit} colors={c} source={<Src s={c.source} />}>
        <div className="c-kinds">
          <section><h3 className="smallhead">{k21.others}</h3>
            <Ranges id="money-0" names={250} room={76} axis={scale} rows={young[1].filter((q) => !five.has(q[0])).map(row)} /></section>`],
  [`rows={of.map(row(false))} /></section>))}</div>
      </Plate>`, `rows={of.map(row)} /></section>))}</div>
      </Plate></Band>`],
  [`row = (red: boolean) => ([name, v, mark, note, printed]: Kind[1][number]): Row => ({ name, note: <T s={note} />, lead: red, lanes: [{ lo: 0, hi: v, c: red ? "red" : mark, say: printed ?? n(v) }] });`, `row = ([name, v, mark, note, printed]: Kind[1][number]): Row => ({ name, note: <T s={note} />, lanes: [{ lo: 0, hi: v, c: mark, say: printed ?? n(v) }] });`],
]);
edit(A + "PagesD.tsx", [
  [`<li key={c}><i aria-hidden="true" />{named(c)}</li>`, `<li key={c}>{named(c)}</li>`],
  [`k === 1 ? <span key={k} className="note">none named</span> : ""`, `""`],
  [`<section key={name}><h2 className="smallhead">`, `<section key={name} data-again={i ? 1 : undefined}><h2 className="smallhead">`],
  [`<Plate id="rungs" head title={s.title} unit={s.unit} colors={s}>`, `<Plate id="rungs" head title={s.title} unit={\`\${s.unit} \${s.none}\`} colors={s}>`],
  [`{plants.length > 1 ? <span className="note">{plants.length === 2 ? "two" : plants.length === 3 ? "three" : "four"} here</span> : null}`, ``],
  [`className="d-co-head"><span>`, `className="d-co-head" data-most={c === cols[0] ? 1 : undefined}><span>`],
]);
edit(A + "PagesE.tsx", [
  [`        <Ranges id="due" names={470} room={20} axis={{ lo: month("2026-12-24"), hi: month("2028-05"), ticks: YEARS.map(([v, say, sm]) => ({ v: month(v), say, sm })) }}
          rows={u.of.map((q, i) => ({ lead: i === LEAD(u.of), name: q.when, note: <T s={q.text} />, lanes: [{ lo: month(q.from), hi: q.from === q.to ? month(q.from) : month(q.to, true), c: q.from === q.to ? (i === LEAD(u.of) ? "red-ring" : "ring") : "line" }] }))} />`,
   `        <div className="e-when">{parts.map(([say, of]) => <section key={say} style={{ "--n": of.length } as CSSProperties}><h3 className="smallhead"><b className="fig">{of.length}</b>{say}</h3><ul>{of.map((q) => <li key={q.text} data-lead={q === u.of[LEAD(u.of)] ? 1 : undefined}><b>{q.when}</b><span><T s={q.text} /></span></li>)}</ul></section>)}</div>`],
  [`const YEARS = [["2027-01", "January 2027", "2027"], ["2027-04", "April", ""], ["2027-07", "July", "July"], ["2027-10", "October", ""], ["2028-01", "January 2028", "2028"], ["2028-04", "April", ""]];\n`, ``],
  [`  const u = w.unknown, g = u.gave;`, `  const u = w.unknown, g = u.gave;\n  let from = 0;\n  const parts = (u.parts as [string, number][]).map(([say, k]) => { const of = u.of.slice(from, from + k); from += k; return [say, of] as const; });`],
  [`parts: [{ v: Number(v), c: "ink" }, { v: 15 - Number(v), c: "line" }]`, `parts: [{ v: Number(v), c: name === g.rows[0][0] ? "red" : "grey" }, { v: 15 - Number(v), c: "line" }]`],
  [`import { month, Ranges, Src, Stacks } from "./Parts";`, `import { Src, Stacks } from "./Parts";\nimport "./e.css";`],
  [`import type A from`, `import type { CSSProperties } from "react";\nimport type A from`],
]);
edit("site/components/thesis/paper/PaperShell.tsx", [
  [`Next: {pages[i + 1].label}</a>`, `Next: {pages[i + 1].label}{pages[i + 1].head ? <span className="next-says">{pages[i + 1].head}</span> : null}</a>`],
]);
edit("site/components/thesis/paper/Head.tsx", [
  [`<p className="pm-fog-head">Sources and methods</p><p>Each small number is a source; <a href="#sources">Sources</a> lists them all, with their addresses. <a href="#full">Full text</a> is the thesis as it was written, whole.</p>`, `<p>Small numbers lead to their sources, and † marks our own sums. <a href="#sources">All the sources</a>, with their addresses. <a href="#full">The full text</a>, as it was first written.</p>`],
]);
edit("site/app/thesis/on-site-power-for-ai-datacenters/page.tsx", [
  [`...words.niche.inside.map(([key]) => ({ key, label: label[key], body: body[key] })),`, `...words.niche.inside.map(([key]) => ({ key, label: label[key], head: (w as unknown as Record<string, { head: string }>)[key].head, body: body[key] })),`],
]);
edit("site/components/thesis/paper/Pages.tsx", [[`<span>{l.plain}{urls.map(`, `<span>{curly(l.plain)}{urls.map(`]]);

add(A + "aip.css", `
/* the second read's mends (session 44108): words for a phone only, and marks a finger can tell apart */
.np .near { display: none; } .np .turn a.next:has(.next-says) { text-align: right; max-width: 640px; margin-left: auto; text-decoration: none; } .np .next-says { display: block; font-size: 16px; font-weight: 400; line-height: 1.35; margin-top: 3px; }
@media (max-width: 899px) { .np .near { display: inline; } .np .far { display: none; } .np .turn a.next { margin-left: auto; text-align: right; } .np .mark a, .np .mark > [data-src="a"] { display: inline-block; min-width: 24px; text-align: center; padding: 6px 0; margin-block: -10px; } .np .mark > * + * { margin-left: 2px; } .np .more { text-decoration: underline; text-underline-offset: 4px; } }
`);
add(A + "a.css", `
/* the second read's mends (session 44108) */
.np .a-draft { color: var(--ink); } .np .a-draft b { color: var(--cardinal); font-weight: 600; } .np .a-dates li[data-done="0"]::before { border-color: var(--ink); }
.np .a-deal { grid-template-columns: 250px 56px minmax(0, 1fr) 270px; } .np .a-deal-bar { position: relative; height: 20px; align-self: stretch; } .np .a-deal-bar > u { position: absolute; top: -9px; bottom: -9px; border-left: 1px solid #E9E5DC; } .np .a-deal-bar > .rng-bar { top: 3px; height: 14px; background: #FFFFFF; } .np .a-deal-bar > .rng-pt { top: 4px; } .np .a-deal-bar > .fig { position: absolute; top: 0; white-space: nowrap; background: #FFFFFF; padding-right: 3px; }
.np .a-deal-ticks { position: relative; height: 18px; text-align: left !important; } .np .a-deal-ticks > .fig { position: absolute; bottom: 0; transform: translateX(-50%); }
@media (min-width: 900px) and (max-width: 1199px) { .np .a-deal { grid-template-columns: 190px 50px minmax(0, 1fr) 200px; gap: 0 14px; } }
@media (max-width: 899px) { .np .a-deal { grid-template-columns: minmax(0, 1fr); gap: 3px; } .np .a-deal > * { grid-column: 1 !important; grid-row: auto !important; text-align: left; } .np .a-deal-mw { text-align: left !important; } .np .a-deal-bar { height: 22px; margin-right: 84px; } .np .a-deal-bar > u { top: 0; bottom: 0; } }
`);
add(A + "b.css", `
/* the second read's mends (session 44108) */
@media (max-width: 899px) { .np .b-slip .b-what { margin-top: 5px; } }
`);
add(A + "c.css", `
/* the second read's mends (session 44108) */
.np .c-permit-in > u { position: absolute; top: 0; bottom: -14px; border-left: 1px solid #E9E5DC; } .np .c-permit-axis { padding: 0 0 5px; } .np .c-permit-axis .c-permit-in { height: 18px; } .np .c-permit-axis span { position: absolute; bottom: 0; font-size: 13px; color: var(--grey); white-space: nowrap; } .np .c-permit-axis + .c-permit { border-top-color: var(--ink); } .np .c-ends { background: #FFFFFF; padding: 0 3px 0 0; }
.np .c-none { background: #FFFFFF; width: max-content; padding-right: 10px; } .np .c-count { margin-bottom: 0; } .np .c-count [data-c="grey"] .rng-inside { color: var(--ink); }
.np .c-five { list-style: none; margin: 26px 0 0; padding: 0; display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 0 22px; font-size: 14px; line-height: 1.38; } .np .c-five li { border-top: 2px solid var(--cardinal); padding-top: 9px; } .np .c-five li[data-rest] { border-top-color: var(--quiet); } .np .c-five li > * { display: block; } .np .c-five b { font-weight: 600; } .np .c-five .fig { font-size: 21px; margin: 3px 0 2px; }
@media (max-width: 899px) {
  .np .c-five { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 18px 20px; } .np .c-permit-axis > p { display: none; }
  .np .c-leaves.c-shut { display: inline; } .np .c-leaves.c-shut .mark { margin-left: 0; }
  .np .c-dues { margin-top: 16px !important; } .np .c-time .c-dues li { border: 0; border-left: 1.5px dashed var(--quiet); margin-left: 6px; padding: 0 0 18px 20px; position: relative; } .np .c-dues li:last-child { padding-bottom: 0; } .np .c-dues .c-lead { position: static; height: 0; } .np .c-dues .c-lead::before { display: none; } .np .c-dues .c-lead .rng-pt { left: -0.75px; top: 5px; } .np .c-dues .c-due { padding-top: 0; }
}
`);
add(A + "d.css", `
/* the second read's mends (session 44108): one line of column names for all six tables, and the company where most investors meet */
.np .d-co-head[data-most] span { font-weight: 650; color: var(--ink); } @media (min-width: 900px) { .np .d-tables section[data-again] .ledger thead { visibility: collapse; } }
`);
fs.writeFileSync(A + "e.css", `/* chain 1002 (session 44108): when each answer is due, by time and not on a scale */
.np .e-when { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 0 32px; } .np .e-when > section { border-top: 1px solid var(--ink); padding-top: 10px; } .np .e-when .smallhead { min-height: 82px; } .np .e-when .smallhead .fig { display: block; font-size: 34px; line-height: 1.15; font-weight: 400; letter-spacing: -0.05em; }
.np .e-when ul { list-style: none; margin: 8px 0 0; padding: 0; font-size: 14px; line-height: 1.45; } .np .e-when li { border-top: 1px solid var(--hair); padding: 9px 0 11px; } .np .e-when li > b { display: block; font-weight: 600; } .np .e-when li[data-lead] > b { color: var(--cardinal); }
@media (max-width: 899px) { .np .e-when { grid-template-columns: minmax(0, 1fr); gap: 26px; } .np .e-when .smallhead { min-height: 0; display: flex; align-items: baseline; gap: 10px; } }
`);
if (bad) { console.log("nothing written"); process.exitCode = 1; } else { for (const [p, s] of Object.entries(out)) fs.writeFileSync(p, s); console.log("written", Object.keys(out).length); }
