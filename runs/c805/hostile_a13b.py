"""Chain 805 (session 12410), hostile read A13, second step: the closed rule checked in ask()'s own runTool wrapper (which
every call passes, Ask ERCOT's own tools included), the two call sites put back, and tools.ts's helper renamed so it
does not shadow the tablesNamed ask.ts already reads. Run from the repository root."""
from pathlib import Path


def edit(path, reps):
    p = Path(path)
    s = p.read_text(encoding="utf-8")
    for a, b in reps:
        assert s.count(a) == 1, (path, a[:80])
        s = s.replace(a, b)
    assert chr(0x2014) not in s
    p.write_text(s, encoding="utf-8")


edit("site/lib/chat/tools.ts", [
    ("/** The tables a call names: describe_table's and query's table, compare's two. */\nexport function tablesNamed(",
     "/** The tables a call names: describe_table's and query's table, compare's two. */\nexport function closedTablesIn("),
    ("if (tablesNamed(name, a).some((t) => closed.test(t))) return { out: { error: CLOSED_MESSAGE }, isError: true };",
     "if (closedTablesIn(name, a).some((t) => closed.test(t))) return { out: { error: CLOSED_MESSAGE }, isError: true };"),
])

edit("site/lib/chat/ask.ts", [
    ("const outs = await Promise.all(plan.calls.map((c) => runTool(c.name, c.input, scope, opts.closed ?? null)));",
     "const outs = await Promise.all(plan.calls.map((c) => runTool(c.name, c.input, scope)));"),
    ("const outs = await Promise.all(blocks.map((b, i) => (slots[i] ? runTool(b.name, b.input, scope, opts.closed ?? null) : null)));",
     "const outs = await Promise.all(blocks.map((b, i) => (slots[i] ? runTool(b.name, b.input, scope) : null)));"),
    ("import { cataloguedNames, nearestFor, runTool as runWarehouseTool, scopeOf, type Scope } from \"./tools\";",
     "import { CLOSED_MESSAGE, cataloguedNames, closedTablesIn, nearestFor, runTool as runWarehouseTool, scopeOf, type Scope } from \"./tools\";"),
    ("      const got = await (profile?.ownTool?.(name, input) ?? runWarehouseTool(name, input, sc));",
     "      // chain 805 (session 12410), hostile read A13: a table closed to this question is refused before any tool runs\n"
     "      const closed = opts.closed ?? null;\n"
     "      if (closed && closedTablesIn(name, (input ?? {}) as Record<string, unknown>).some((x) => closed.test(x))) return { out: { error: CLOSED_MESSAGE }, isError: true };\n"
     "      const got = await (profile?.ownTool?.(name, input) ?? runWarehouseTool(name, input, sc, closed));"),
])
print("ok")
