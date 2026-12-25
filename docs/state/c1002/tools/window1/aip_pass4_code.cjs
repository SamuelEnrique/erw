// chain 1002, session 44110: the drawings of AI power after its fourth read
const fs = require("fs"), dir = "site/components/thesis/paper/aip/"; const files = {};
const ed = (f, a, b) => { files[f] ??= fs.readFileSync(dir + f, "utf8"); const crlf = files[f].includes("\r\n"); let s = files[f].replace(/\r\n/g, "\n"); if (s.split(a).length !== 2) throw new Error(f + ": " + (s.split(a).length - 1) + " x " + a.slice(0, 70)); s = s.replace(a, () => b); files[f] = crlf ? s.replace(/\n/g, "\r\n") : s; };
const add = (f, t) => { files[f] ??= fs.readFileSync(dir + f, "utf8"); const nl = files[f].includes("\r\n") ? "\r\n" : "\n"; files[f] = files[f].trimEnd() + nl + t.trim().replace(/\n/g, nl) + nl; };
// the front page: ten years, one cell a year, over the wait
ed("PagesA.tsx", `<Plate id="one" head title={q.one.title} unit={q.one.unit} colors={q.one} source={<Src s={q.one.source} />}>
          <Waits w={w} />
        </Plate>`, `<div className="a-two">
          <Plate id="years" head title={q.years.title} unit={q.years.unit} colors={q.years} source={<Src s={q.years.source} />}><TenYears of={q.years} /></Plate>
          <Plate id="one" title={q.one.title} unit={q.one.unit} colors={q.one} source={<Src s={q.one.source} />}>
            <Waits w={w} />
          </Plate>
        </div>`);
ed("PagesA.tsx", `export function Niche({ w }: P) {`, `/** A contract's years, a cell each: gray until the payments have returned the cost, red after it. */
function TenYears({ of }: { of: P["w"]["niche"]["years"] }) {
  const at = pc((100 * of.paid) / of.of);
  return (
    <div className="a-years" data-scale="years">
      <p className="a-years-say" style={{ left: at }}>{of.say}</p>
      <div className="a-years-bar"><i className="rng-part" data-c="grey" data-bar={of.paid} style={{ width: at }} /><i className="rng-part" data-c="red" data-bar={Math.round((of.of - of.paid) * 10) / 10} style={{ width: pc(100 - (100 * of.paid) / of.of) }} />{Array.from({ length: of.of - 1 }, (_, i) => <u key={i} style={{ left: pc((100 * (i + 1)) / of.of) }} />)}</div>
      <p className="a-years-of fig" aria-hidden="true">{Array.from({ length: of.of }, (_, i) => <span key={i}>{i + 1}</span>)}</p>
    </div>
  );
}
export function Niche({ w }: P) {`);
add("a.css", `
.np .a-two > [data-plate] + [data-plate] { margin-top: 30px; } .np .a-years { position: relative; padding-top: 27px; } .np .a-years-say { position: absolute; top: 0; font-size: 14px; font-weight: 600; line-height: 20px; white-space: nowrap; padding-left: 8px; border-left: 1.5px solid var(--ink); height: 27px; margin: 0; }
.np .a-years-bar { position: relative; display: flex; height: 30px; } .np .a-years-bar > i { height: 30px; display: block; } .np .a-years-bar > u { position: absolute; top: 0; bottom: 0; width: 2px; margin-left: -1px; background: #FFFFFF; } .np .a-years-of { display: grid; grid-template-columns: repeat(10, minmax(0, 1fr)); font-size: 13px; color: var(--grey); text-align: center; margin: 6px 0 0; }
@media (max-width: 899px) { .np .hero.first-drawn > .a-two { order: 1; margin-top: 26px; } .np .hero.first-drawn > div:first-child > :is(.deck + .deck, .a-draft) { order: 2; margin-top: 24px; } .np .hero.first-drawn .sides { order: 3; } }`);
// a figure stands to the left of its bar where the rule would cut it; a point stands over the rule
ed("Parts.tsx", `open?: boolean; name?: string };`, `open?: boolean; name?: string; /** print the figure before the bar */ before?: boolean };`);
ed("Parts.tsx", `<span className="rng-say" style={{ left: \`calc(\${b}% + \${point ? 12 : 8}px)\` }}>{q.name`, `<span className="rng-say" data-before={q.before ? 1 : undefined} style={q.before ? { right: \`calc(\${100 - a}% + 8px)\` } : { left: \`calc(\${b}% + \${point ? 12 : 8}px)\` }}>{q.name`);
add("aip.css", `.np .rng-pt { z-index: 3; } .np .rng-say[data-before] { padding: 0 0 0 3px; }`);
ed("PagesB.tsx", `lanes: of.map(([, lo, hi, mark]) => ({ lo, hi, c: mark, say: span(lo, hi) })),`, `lanes: of.map(([, lo, hi, mark]) => ({ lo, hi, c: mark, say: span(lo, hi), before: hi < texas[1] })),`);
// what runs: the ten sites beside the counts, and the headline's figure large
ed("PagesB.tsx", `      <Plate id="ten" head title={m.ten.title}>`, `      <div className="cols c-48 b-open"><Plate id="ten" head title={m.ten.title}>`);
ed("PagesB.tsx", `      <Plate id="count" title={c.title} unit={c.unit} source={<Src s={c.source} />}>`, `      <Plate id="count" head title={c.title} unit={c.unit} source={<Src s={c.source} />}>`);
ed("PagesB.tsx", `wide={360} c={i ? "grey" : "red"} />, <T key="as" s={as} />])} /></div>
      </Plate>`, `wide={200} c={i > 1 ? "grey" : i ? "ink" : "red"} />, <T key="as" s={as} />])} /></div>
      </Plate></div>`);
add("b.css", `
.np .b-count { --mini: 170px; } .np .b-open { align-items: start; } .np .b-open > [data-plate] { margin-top: 0; } .np .b-open .b-ten { flex-direction: column; gap: 18px; } .np .b-count tbody tr:first-child .mini .fig { font-size: 26px; color: var(--cardinal); line-height: 1; }
@media (max-width: 899px) { .np .b-count { --mini: 210px; } .np .b-open > [data-plate] + [data-plate] { margin-top: 26px; } }
.np .b-year > i { background: var(--quiet); } .np .b-year[data-red] > i { background: var(--cardinal); } .np .b-year[data-red] > .fig { color: var(--cardinal); }`);
ed("PagesB.tsx", `{rows.map(([name, a, b]) => (
          <div key={name} className="b-year"`, `{rows.map(([name, a, b], i) => (
          <div key={name} className="b-year" data-red={i < 2 ? 1 : undefined}`);
ed("PagesB.tsx", `{YEARS.map((q, i) => <u key={q} style={{ left: \`\${(100 * i) / 6}%\` }} />)}<u className="b-today"`, `{YEARS.map((q, i) => (q === 2027 ? null : <u key={q} style={{ left: \`\${(100 * i) / 6}%\` }} />))}<u className="b-today"`);
// afterwards: the headline's two sales in red
ed("PagesC.tsx", `<li key={name} style={vars({ "--lo": lo / TOP, "--hi": hi / TOP })}>`, `<li key={name} data-lead={c === "red" ? 1 : undefined} style={vars({ "--lo": lo / TOP, "--hi": hi / TOP })}>`);
add("c.css", `.np .c-prices li[data-lead] .c-price { color: var(--cardinal); }`);
// investors: ours in ink, the others in gray; beliefs: the case each red one breaks
ed("PagesD.tsx", `<th key={c} scope="col" className="d-co-head" data-most={c === cols[0] ? 1 : undefined}>`, `<th key={c} scope="col" className="d-co-head" data-out={typeof named(c) === "string" ? 1 : undefined} data-most={c === cols[0] ? 1 : undefined}>`);
add("d.css", `.np .d-grid .d-co-head[data-out] span { color: var(--grey); font-weight: 400; }`);
ed("PagesE.tsx", `<div><h3 className="subhead" style={{ fontSize: 22 }}>`, `<div>{(b.breaks as Record<string, string>)[q[0]] ? <p className="kicker e-breaks">{(b.breaks as Record<string, string>)[q[0]]}</p> : null}<h3 className="subhead" style={{ fontSize: 22 }}>`);
add("e.css", `.np .e-breaks { margin: 0 0 6px; }`);
for (const f in files) fs.writeFileSync(dir + f, files[f]); console.log("code done", Object.keys(files).join(" "));
