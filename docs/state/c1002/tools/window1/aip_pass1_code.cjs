const fs = require("fs"), A = "site/components/thesis/paper/aip/"; let bad = 0; const out = [];
const edit = (p, list) => { let s = fs.readFileSync(p, "utf8").replace(/\r\n/g, "\n"); for (const [a, b] of list) { const k = s.split(a).length - 1; if (k !== 1) { bad += 1; console.log("!!", p.split("/").pop(), k, a.slice(0, 120)); continue; } s = s.replace(a, () => b); } out.push([p, s]); };
const add = (p, css) => out.push([p, fs.readFileSync(p, "utf8").replace(/\r\n/g, "\n").trimEnd() + "\n" + css]);

edit(A + "Parts.tsx", [
  [`export type Axis = { lo: number; hi: number; ticks: { v: number; say: ReactNode }[];`, `export type Axis = { lo: number; hi: number; ticks: { v: number; say: ReactNode; /** shorter words for a phone; "" for none */ sm?: string }[];`],
  [`data-first={x(t.v) < 2 ? 1 : undefined}>{t.say}</span>)}{rules`, `data-first={x(t.v) < 2 ? 1 : undefined}>{t.sm === undefined ? t.say : <><span className="far">{t.say}</span><span className="near">{t.sm}</span></>}</span>)}{rules`],
  [`style={{ width: Math.max(1, (wide * v) / top) }} />`, `style={{ width: \`max(1px, calc(var(--mini, \${wide}px) * \${v / top}))\` }} />`],
]);
edit(A + "PagesA.tsx", [
  [`ticks: at([0, 12, 24, 36, 48, 60, 72, 84]) }}\n  rows={`, `ticks: [0, 1, 2, 3, 4, 5, 6, 7].map((y) => ({ v: 12 * y, say: y === 7 ? "7 years" : y })) }}\n  rows={`],
  [`lanes: [{ lo, hi, c, say: span(lo, hi) }] }))} />;\n}`, `lanes: c === "ink" ? [{ lo, hi: lo, c: "dot", say: \`\${lo}, the median\` }, { lo: hi, hi, c: "dot", say: \`\${hi}, the average\` }] : [{ lo, hi, c, say: \`\${span(lo, hi)} months\` }] }))} />;\n}`],
  [`      <Band><nav aria-label={q.insideHead}><h2 className="kicker">{q.insideHead}</h2>`, `      <Band><nav aria-label={q.insideHead}><h2 className="kicker">{q.insideHead}</h2><div className="cols c-444 ruled a-routes">{(q.routes as unknown as [string, string[]][]).map(([who, to]) => <p key={who}><b>{who}</b>{to.map((k) => <a key={k} href={\`#\${k}\`}>{q.inside.find((i) => i[0] === k)?.[1]}</a>)}</p>)}</div>`],
  [`      <div className="cols ruled c-444 facts3 a-facts">{q.facts.map(([k, v, t]) => <div key={k}><h2 className="smallhead">{k}</h2><p className="big fig">{v}</p><p className="note"><T s={t} /></p></div>)}</div>\n`, `      <p className="says-it a-ended"><T s={q.ended} /></p>\n`],
  [`<Band><div className="cols c-75">\n        <Plate id="loss"`, `<Band><div className="cols c-75 a-loss">\n        <Plate id="loss"`],
]);
edit(A + "PagesB.tsx", [
  [`type Plant = [string, number | null, string, string];`, `type Plant = [site: string, mw: number | null, what: string, whose: string, printed?: string];\n/** under the last group a contract is an outline, and what is only permitted or planned a dashed one */\nconst PLANNED = new Set(["GW Ranch, Pecos County, Texas", "Jupiter, New Mexico, for Oracle"]);`],
  [`      <Plate id="plants" head title={m.title} unit={m.unit} colors={m} source={<Src s={m.source} />}>`, `      <Plate id="count" head title={c.title} unit={c.unit} source={<Src s={c.source} />}>
        <div className="b-count"><Ledger cap={c.title} cols={c.cols} rows={rows.map(([who, what, gw, as], i) => [who, what, <Mini key="gw" v={gw} top={191} wide={360} c={i ? "grey" : "red"} />, <T key="as" s={as} />])} /></div>
      </Plate>
      <Band><Plate id="plants" head title={m.title} unit={m.unit} colors={m} source={<Src s={m.source} />}>`],
  [`{of.map(([site, mw, what, whose]) => (`, `{of.map(([site, mw, what, whose, printed]) => (`],
  [`<div className="b-track">{mw === null ? null : <><i className="rng-part" data-c={mark} data-bar={mw} style={{ width: \`\${(100 * mw) / MOST}%\`, height: 18 }} /><span className="fig">{n(mw)}</span></>}</div>`, `<div className="b-track">{mw === null ? <span className="note">{printed}</span> : <><i className="rng-part" data-c={mark !== "dash" || PLANNED.has(site) ? mark : "line"} data-bar={mw} style={{ width: \`\${(100 * mw) / MOST}%\`, height: 18 }} /><span className="fig">{printed || n(mw)}</span></>}</div>`],
  [`            </section>))}
        </div>
      </Plate>
      <Band><Wide head={c.head} text={c.text} />
        <Plate id="count" title={c.title} unit={c.unit} source={<Src s={c.source} />}>
          <div className="b-count"><Ledger cap={c.title} cols={c.cols} rows={rows.map(([who, what, gw, as], i) => [who, what, <Mini key="gw" v={gw} top={191} wide={150} c={i ? "grey" : "red"} />, <T key="as" s={as} />])} /></div>
        </Plate></Band>`, `            </section>))}
        </div>
      </Plate></Band>
      <Band><Wide head={c.head} text={c.text} /></Band>`],
  [`const YEARS = [2025, 2026, 2027, 2028, 2029, 2030], MONTHS = 72;\nconst big = (s: string) => s.charAt(0).toUpperCase() + s.slice(1);`, `const YEARS = [2025, 2026, 2027, 2028, 2029, 2030], MONTHS = 72, TODAY = "2026-12-24";\nconst SAID: Record<string, string> = { kept: "Kept or beaten", late: "Late", due: "Not yet due" };\nconst Years = ({ again }: { again?: boolean }) => <div className={\`b-slip b-years\${again ? " b-again" : ""}\`} aria-hidden="true"><span /><div className="b-cal">{YEARS.map((q, i) => <span key={q} className="fig" style={{ left: \`\${(100 * i) / 6}%\` }}>{q}</span>)}{again ? null : <span className="b-today-say" style={{ left: \`\${(100 * month(TODAY, true)) / MONTHS}%\` }}>24 December 2026</span>}</div><span /></div>;`],
  [`          <div className="b-slip b-years" aria-hidden="true"><span /><div className="b-cal">{YEARS.map((q, i) => <span key={q} className="fig" style={{ left: \`\${(100 * i) / 6}%\` }}>{q}</span>)}</div><span /></div>\n`, `          <Years />\n`],
  [`              <h3 className="b-group">{big(so)}</h3>
              {t.rows.filter`, `              <h3 className="b-group">{SAID[so]}</h3><Years again />
              {t.rows.filter`],
  [`                    {YEARS.map((q, i) => <u key={q} style={{ left: \`\${(100 * i) / 6}%\` }} />)}\n`, `                    {YEARS.map((q, i) => <u key={q} style={{ left: \`\${(100 * i) / 6}%\` }} />)}<u className="b-today" style={{ left: \`\${(100 * month(TODAY, true)) / MONTHS}%\` }} />\n`],
  [`                </div>); })}
            </section>))}
        </div>
        <section className="b-days">
          <h3 className="b-group">{big(d.so)}</h3>
          <div className="b-slip">
            <p className="b-name">{d.who}</p>
            <div data-scale="days">{[[d.first, "pale"], [d.now, "ink"]].map(([v, c]) => <div key={c} className="b-day"><i className="rng-part" data-c={c} data-bar={v} style={{ width: \`\${(36 * Number(v)) / 90}%\`, height: 12 }} /><span className="fig">{v}</span></div>)}</div>
            <p className="b-what"><T s={d.say} /></p>
          </div>
        </section>
`, `                </div>); })}
              {so === "kept" ? <div className="b-slip"><p className="b-name">{d.who}</p><p className="b-words"><T s={d.say} /></p></div> : null}
            </section>))}
        </div>
`],
  [`      <Band><h2 className="head">{r.none.head}</h2><ul className="plain two-up b-none">{r.none.of.map((q) => <li key={q}><T s={q} /></li>)}</ul></Band>`, `      <Band><h2 className="head">{r.none.head}</h2><div className="cols c-444 ruled b-none">{(r.none.of as unknown as [string, string[]][]).map(([k, of]) => <div key={k}><h3 className="smallhead">{k}</h3><ul className="plain">{of.map((q) => <li key={q}><T s={q} /></li>)}</ul></div>)}</div></Band>`],
]);
edit(A + "PagesC.tsx", [
  [`<i key={q[0]} data-c={c.legend[g][0]} />)}</span><span className="c-grp-say">`, `<i key={q[0]} data-c={g ? "red" : "ink"} />)}</span><span className="c-grp-say">`],
  [`{years === null ? null : <span className="c-track">`, `{years === null ? <span className="c-track note">length not disclosed</span> : <span className="c-track">`],
  [`type Kind = [string, [string, number, string, string][]];`, `type Kind = [string, [name: string, v: number, mark: string, note: string, printed?: string][]];`],
  [`parts = c.parts as unknown as Kind[], high = 2.5;`, `parts = c.parts as unknown as Kind[], high = 2.5, k21 = c.count, five = new Set(k21.five);
  const [young, ...others] = parts, inIt = k21.five.map((q) => young[1].find((r) => r[0] === q)!), sum = inIt.reduce((a, q) => a + q[1], 0), rest = k21.all - sum;
  const scale = { lo: 0, hi: 6000, ticks: at([0, 2000, 4000, 6000]) }, row = (red: boolean) => ([name, v, mark, note, printed]: Kind[1][number]): Row => ({ name, note: <T s={note} />, lead: red, lanes: [{ lo: 0, hi: v, c: red ? "red" : mark, say: printed ?? n(v) }] });`],
  [`        <div className="c-kinds">{parts.map(([kind, of], k) => (
          <section key={kind}><h3 className="smallhead">{kind}</h3>
            <Ranges id={\`money-\${k}\`} names={250} room={62} axis={{ lo: 0, hi: 6000, ticks: at([0, 2000, 4000, 6000]) }}
              rows={of.map(([name, v, mark, note]) => ({ name, note: <T s={note} />, /* the five rounds of the headline are the closed ones among the young companies */ lead: k === 0 && mark === "ink", lanes: [{ lo: 0, hi: v, c: k === 0 && mark === "ink" ? "red" : mark, say: n(v) }] }))} /></section>))}</div>`, `        {/* the headline as one bar: the five in red, and what the other sixteen make together */}
        <div className="c-count" data-scale="count"><p className="plate-title">{k21.title}</p>
          <div className="c-count-bar">{[...inIt.map((q) => [q[0], q[1], "red"] as const), [k21.rest, rest, "grey"] as const].map(([name, v, c]) => <i key={name} className="rng-part" data-c={c} data-bar={v} style={{ width: \`\${(100 * v) / k21.all}%\` }}>{v > 500 ? <span className="rng-inside">{name.split(" ")[0] === "The" ? k21.rest : name.split(" ")[0]} {n(v)}</span> : null}</i>)}</div>
          <div className="c-count-say"><p style={{ width: \`\${(100 * sum) / k21.all}%\` }}><b>Five rounds, {Math.round((100 * sum) / k21.all)} percent</b></p><p><b>Sixteen, {Math.round((100 * rest) / k21.all)} percent</b></p></div></div>
        <div className="c-kinds">
          <section><h3 className="smallhead">{young[0]}</h3>
            <Ranges id="money-0" names={250} room={76} axis={scale} groups={[{ at: 6, say: k21.others }]}
              rows={[...inIt.map(row(true)), { name: k21.rest, note: "at 150 or less each", lanes: [{ lo: 0, hi: rest, c: "grey", say: n(rest) }] }, ...young[1].filter((q) => !five.has(q[0])).map(row(false))]} /></section>
          {others.map(([kind, of], k) => (
            <section key={kind}><h3 className="smallhead">{kind}</h3>
              <Ranges id={\`money-\${k + 1}\`} names={250} room={76} axis={scale} rows={of.map(row(false))} /></section>))}</div>`],
  [`import { at, month, n, Ranges, span, Src, Stacks } from "./Parts";`, `import { at, month, n, Ranges, span, Src, Stacks, type Row } from "./Parts";`],
]);
edit(A + "PagesD.tsx", [
  [`...q.slice(1, 6).map((c, k) => (c ? <T key={k} s={c} /> : ""))])} />`, `...q.slice(1, 6).map((c, k) => (c ? <T key={k} s={c} /> : k === 1 ? <span key={k} className="note">none named</span> : ""))])} />`],
  [`const b = w.buyers, rows = b.rows as unknown as [string, [string, number, string, string][]][]`, `const b = w.buyers, rows = b.rows as unknown as [string, [name: string, v: number, mark: string, say: string, printed?: string][]][]`],
  [`<h3 className="smallhead">{who}</h3>
              <div>{plants.map(([name, v, c, say]) => (`, `<h3 className="smallhead" data-lead={who === "Meta" ? 1 : undefined}>{who}{plants.length > 1 ? <span className="note">{plants.length === 2 ? "two" : plants.length === 3 ? "three" : "four"} here</span> : null}</h3>
              <div>{plants.map(([name, v, c, say, printed]) => (`],
  [`style={{ left: \`calc(\${x(v)} + 8px)\` }}>{n(v)}</span>`, `style={{ left: \`calc(\${x(v)} + 8px)\` }}>{printed ?? n(v)}</span>`],
]);
edit(A + "PagesE.tsx", [
  [`const YEARS = [["2027-01", "January 2027"], ["2027-04", "April"], ["2027-07", "July"], ["2027-10", "October"], ["2028-01", "January 2028"], ["2028-04", "April"]];`, `const YEARS = [["2027-01", "January 2027", "2027"], ["2027-04", "April", ""], ["2027-07", "July", "July"], ["2027-10", "October", ""], ["2028-01", "January 2028", "2028"], ["2028-04", "April", ""]];`],
  [`ticks: YEARS.map(([v, say]) => ({ v: month(v), say })) }}`, `ticks: YEARS.map(([v, say, sm]) => ({ v: month(v), say, sm })) }}`],
  [`(i === LEAD(u.of) ? "red" : "dot") : "line" }]`, `(i === LEAD(u.of) ? "red-ring" : "ring") : "line" }]`],
]);
edit(A + "Terms.tsx", [
  ["back = paid === null ? null : `${words.back} ${Math.max(1, Math.ceil(paid / 12))}`", "back = paid === null ? null : words.back.replace(\"{n}\", Math.max(0, (paid - q.build) / 12).toFixed(1))"],
]);
edit("site/components/thesis/paper/Head.tsx", [[`Investment theses on one energy niche at a time`, `One energy niche at a time`]]);
edit("site/lib/thesis/aipmd.ts", [
  ["    const head = q.publisher && !q.title.toLowerCase().startsWith(q.publisher.toLowerCase()) ? `${q.publisher}: ${q.title}` : q.title,", "    // the publisher once: not again where the title opens with its name, and the public file's own publisher for a table of ours\n    const by = q.publisher.replace(/^Energy Research Warehouse, from /, \"\"), head = by && !q.title.toLowerCase().startsWith(by.split(\",\")[0].toLowerCase()) ? `${by}: ${q.title}` : q.title,"],
]);
add(A + "aip.css", `
/* the first read's mends (session 44105) */
.np .plate-src:empty { display: none; } .np .rng-tick .near { display: none; }
@media (max-width: 899px) { .np .rng-tick .far { display: none; } .np .rng-tick .near { display: inline; } }
`);
add(A + "a.css", `
/* the first read's mends (session 44105): three ways in, one dated line of five columns, a mark of one size, words before a drawing on a phone */
.np .a-routes { margin: 10px 0 26px; font-size: 15px; } .np .a-routes b { display: block; font-family: var(--font-serif); font-size: 19px; font-weight: 650; margin-bottom: 5px; } .np .a-routes a { margin-right: 18px; }
.np .a-dates li[data-done="0"] { grid-column: span 4; } .np .a-ended { max-width: 34em; }
.np .a-lanes td .sw, .np .a-lanes [data-pair] td .sw { width: 30px; height: 30px; }
@media (max-width: 899px) { .np .a-loss { display: flex; flex-direction: column-reverse; gap: 24px; } .np .a-line::after { content: "In order, not to scale."; font-size: 13px; color: var(--grey); position: static; } }
`);
add(A + "b.css", `
/* the first read's mends (session 44105) */
.np .b-count { --mini: 360px; } .np .b-count .mini i { height: 16px; } .np .b-track > .note { white-space: nowrap; }
.np .b-cal > u.b-today { border-left: 1.5px solid var(--ink); } .np .b-years .b-cal > .b-today-say { font: 600 13px/1.2 var(--font-sans); color: var(--ink); top: -17px; transform: translateX(-50%); white-space: nowrap; background: #FFFFFF; } .np .b-slips { padding-top: 14px; }
.np .b-words { grid-column: 2 / 4; font-size: 14px; line-height: 1.45; } .np .b-again { display: none; }
@media (min-width: 900px) { .np .b-steps { --u: calc((100% - 160px) / 9); grid-template-columns: calc(2 * var(--u) + 14px) calc(3 * var(--u) + 28px) calc(3 * var(--u) + 28px) var(--u); } }
@media (max-width: 899px) {
  .np .b-count { --mini: 210px; } .np .b-words { grid-column: 1; } .np .b-steps { display: flex; flex-direction: column; } .np .b-aside { order: 9; padding: 22px 0 0; }
  .np .b-slip.b-again { display: block; position: relative; border-top: 0; padding: 0; } .np .b-years:not(.b-again) .fig { visibility: hidden; } .np .b-years .b-cal > .b-today-say { top: 2px; }
}
`);
add(A + "c.css", `
/* the first read's mends (session 44105): the twenty-one rounds as one bar */
.np .c-count { margin-bottom: 34px; } .np .c-count [data-c] { box-sizing: border-box; forced-color-adjust: none; print-color-adjust: exact; -webkit-print-color-adjust: exact; } .np .c-count [data-c="red"] { background: var(--cardinal); } .np .c-count [data-c="grey"] { background: var(--quiet); }
.np .c-count-bar { display: flex; height: 58px; margin-top: 10px; } .np .c-count-bar > i { height: 100%; } .np .c-count .rng-inside { font-size: 15px; } .np .c-count-say { display: flex; font-size: 15px; margin-top: 7px; } .np .c-count-say p { flex: none; }
.np .c-kinds .rng-group b { font-family: var(--font-sans); font-size: 14px; font-weight: 600; }
@media (max-width: 899px) { .np .c-lines { display: none; } .np .c-count .rng-inside { font-size: 12.5px; white-space: normal; line-height: 1.15; left: 5px; right: 2px; } .np .c-count-say { font-size: 13px; } }
`);
add(A + "d.css", `
/* the first read's mends (session 44105) */
.np .d-buyer .smallhead[data-lead] { color: var(--cardinal); } .np .d-buyer .smallhead .note { display: block; font-family: var(--font-sans); font-weight: 400; margin-top: 2px; }
`);
if (bad) { console.log("nothing written"); process.exitCode = 1; } else { for (const [p, s] of out) fs.writeFileSync(p, s); console.log("written", out.length); }
