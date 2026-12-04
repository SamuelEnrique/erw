"""Chain 805 (session 12410): window 3's hostile read on /thesis, the parts the page itself can mend in the reports it
draws (the builder's parts are a separate commit; the reports' own words wait for re-runs once that lands):
  T1, T4  R3 (a Series C for public SolarEdge) and R2 (PitchBook cited, a report mill's market size) off the showcase
  T8      the cards say the five ran on the warehouse machine and that a run from the page draws EIA series only
  T12     a chart from an ERW table names the table's outside publishers in its source line (Berkeley Lab's CC BY 4.0)
  T14     an amount with its currency twice is written once; "not disclosed USD" is the "not disclosed" mark; a sentence
          a report gives several incumbents is shown once
  T16     the Policy table drops its Read column when no row holds one
  brand   the report's 11 px text at 12 px (text-xs)
Run from the repository root."""
from pathlib import Path


def edit(path, reps):
    p = Path(path)
    s = p.read_text(encoding="utf-8")
    for a, b, n in reps:
        assert s.count(a) == n, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    assert chr(0x2014) not in s
    p.write_text(s, encoding="utf-8")


edit("site/lib/thesis/showcase.ts", [
    ("export type Showcase =",
     "// Session 12410 (window 3's hostile read T1 and T4): R3, solar monitoring software, is off the showcase (its Capital\n"
     "// tab gives public SolarEdge a Series C from a report mill), and so is R2, interconnection software (it cites\n"
     "// PitchBook as a public page and takes its market size from a report mill). Each comes back only by a new run\n"
     "// read end to end once the builder refuses both (warehouse/thesis/build.py BLOCKED).\n"
     "export type Showcase =", 1),
    ('  { run_id: "20261204T100520Z-0b17c1", niche: "Interconnection software", minutes: 1.6, usd: 0.28, drawn: 2, sources: 21 },\n', "", 1),
    ('  { run_id: "20261204T103130Z-e22561", niche: "Performance monitoring software for utility-scale solar plants", minutes: 1.9, usd: 0.3, drawn: 1, sources: 28 },\n', "", 1),
])

edit("site/app/thesis/page.tsx", [
    ('<span className="mt-0.5 block text-xs text-muted">Run on 4 December 2026 in {c.minutes} minutes for USD {c.usd.toFixed(2)}</span>',
     '<span className="mt-0.5 block text-xs text-muted">Run on 4 December 2026 on the warehouse machine, in {c.minutes} minutes for USD {c.usd.toFixed(2)}</span>', 1),
    ("""      <ul className="grid gap-3 sm:grid-cols-2">
        {SHOWCASE.map((c) => {""",
     """      {/* session 12410 (hostile read T8): a run from this page goes to GitHub, which holds no warehouse table */}
      <p className="mb-2 max-w-[68ch] text-xs" data-thesis-machine="1">
        These reports were run on the warehouse machine, with its tables. A run from this page draws its trends from EIA
        series only.
      </p>
      <ul className="grid gap-3 sm:grid-cols-2">
        {SHOWCASE.map((c) => {""", 1),
])

edit("site/components/thesis/Report.tsx", [
    ('import Link from "next/link";\nimport type { ReactNode } from "react";\n',
     'import Link from "next/link";\nimport type { ReactNode } from "react";\nimport { erwSourceLine, oneAmount, sameAs } from "@/lib/thesis/cells";\n', 1),
    ("text-[11px]", "text-xs", 5),
    ("{link ? <a href={link} target=\"_blank\" rel=\"noopener noreferrer\" className=\"underline decoration-rule underline-offset-2 hover:text-accent\">{str(s.source_line)}</a> : str(s.source_line)}",
     "{link ? <a href={link} target=\"_blank\" rel=\"noopener noreferrer\" className=\"underline decoration-rule underline-offset-2 hover:text-accent\">{erwSourceLine(str(s.source_line))}</a> : erwSourceLine(str(s.source_line))}", 1),
    ("<td className={`${TD} tabular-nums`}><CellView cell={x?.amount} ctx={ctx} /></td>",
     "<td className={`${TD} tabular-nums`}><CellView cell={oneAmount(x?.amount)} ctx={ctx} /></td>", 1),
    ("          {ps.map((p, i) => (\n            <tr key={i} className=\"border-b border-rule/70\">",
     "          {ps.map((p, i) => (\n            <tr key={i} className=\"border-b border-rule/70\">{/* session 12410 (T14): a sentence given to several companies, once */}", 1),
    ("<td className={`${TD} tabular-nums`}><CellView cell={p?.value} ctx={ctx} /></td>",
     "<td className={`${TD} tabular-nums`}><CellView cell={sameAs(p?.value, ps.slice(0, i).map((q) => q?.value))} ctx={ctx} /></td>", 1),
    ("""  if (!actions.length && !fact) return <Nothing />;
  return (""",
     """  if (!actions.length && !fact) return <Nothing />;
  // session 12410 (hostile read T16): the Read column only when a row holds one
  const read = actions.some((a) => str(a?.read).trim() !== "");
  return (""", 1),
    ("<th className={TH}>Why</th><th className={TH}>Read</th></>}>",
     "<th className={TH}>Why</th>{read ? <th className={TH}>Read</th> : null}</>}>", 1),
    ("                <td className={`${TD} max-w-[20rem] text-xs`}>{str(a?.read)}</td>\n",
     "                {read ? <td className={`${TD} max-w-[20rem] text-xs`}>{str(a?.read)}</td> : null}\n", 1),
])
print("ok")
