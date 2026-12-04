"""Chain 805 (session 12410), hostile read A13, fourth step: every line the tests pin kept byte for byte. The route adds
the closed rule onto ledgerOpts after it is built (the three ask() calls unchanged); ask()'s wrapper keeps its call
line, refuses a closed table before it and drops closed tables from list_tables' answer after it. Run from the root."""
from pathlib import Path


def edit(path, reps):
    p = Path(path)
    s = p.read_text(encoding="utf-8")
    for a, b, n in reps:
        assert s.count(a) == n, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    assert chr(0x2014) not in s
    p.write_text(s, encoding="utf-8")


edit("site/app/api/ask/route.ts", [
    ("...ledgerOpts, ...closedOpts }", "...ledgerOpts }", 3),
    ("  // chain 805 (session 12410), hostile read A13: a reviewer's question reads no battery or storage table\n  const closedOpts = reviewer ? { closed: CLOSED_TO_REVIEWER } : {};\n",
     "", 1),
    ("const ledgerOpts = evaluation ? { step: EVAL_STEP, strictLedger: true, record: true } : {};\n",
     "const ledgerOpts = evaluation ? { step: EVAL_STEP, strictLedger: true, record: true } : {};\n"
     "  // chain 805 (session 12410), hostile read A13: a reviewer's question reads no battery or storage table (ask() reads\n"
     "  // opts.closed; added here so that the three calls below keep their words)\n"
     "  if (reviewer) Object.assign(ledgerOpts, { closed: CLOSED_TO_REVIEWER });\n", 1),
])

edit("site/lib/chat/ask.ts", [
    ("      const got = await (profile?.ownTool?.(name, input) ?? runWarehouseTool(name, input, sc, closed));",
     "      const got = await (profile?.ownTool?.(name, input) ?? runWarehouseTool(name, input, sc));\n"
     "      if (closed) hideClosed(name, got.out, closed);", 1),
    ("import { CLOSED_MESSAGE, cataloguedNames, closedTablesIn, nearestFor,",
     "import { CLOSED_MESSAGE, cataloguedNames, closedTablesIn, hideClosed, nearestFor,", 1),
])

edit("site/lib/chat/tools.ts", [
    ("export async function runTool(name: string, input: unknown, scope: Scope = null, closed: RegExp | null = null)",
     "/** A list_tables answer less the tables closed to this question (its count with it); any other answer as it is. */\n"
     "export function hideClosed(name: string, out: Json, closed: RegExp): void {\n"
     "  if (name !== \"list_tables\" || !Array.isArray(out.tables)) return;\n"
     "  out.tables = (out.tables as Json[]).filter((r) => !closed.test(String(r.table)));\n"
     "  out.n_tables = (out.tables as Json[]).length;\n"
     "}\n\n"
     "export async function runTool(name: string, input: unknown, scope: Scope = null, closed: RegExp | null = null)", 1),
])

edit("tests/test_session12405_window2.py", [
    ('        self.assertIn("const closedOpts = reviewer ? { closed: CLOSED_TO_REVIEWER } : {};", route)\n        self.assertEqual(route.count("...ledgerOpts, ...closedOpts }"), 3)\n',
     '        self.assertIn("if (reviewer) Object.assign(ledgerOpts, { closed: CLOSED_TO_REVIEWER });", route)\n'
     '        self.assertLess(route.index("Object.assign(ledgerOpts"), route.index("const r = await ask("))\n', 1),
    ('        self.assertLess(refuse, ask.index("profile?.ownTool?.(name, input) ?? runWarehouseTool(name, input, sc, closed)"))\n',
     '        self.assertLess(refuse, ask.index("profile?.ownTool?.(name, input) ?? runWarehouseTool(name, input, sc)"))\n'
     '        self.assertIn("if (closed) hideClosed(name, got.out, closed);", ask)\n', 1),
])
print("ok")
