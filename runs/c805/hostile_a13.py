"""Chain 805 (session 12410): window 3's hostile read A13: a review link's question may not read a battery or storage
table (Samuel's ruling of 4 December 2026: no battery tool, page or finding is shown to a reviewer). The tools refuse
such a table at runTool, the one gate every call passes; ask() hands the rule on; the route sets it for a reviewer's
request only (reviewerCap gives a label for a reviewer and null otherwise). Run from the repository root."""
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
    ("export async function runTool(name: string, input: unknown, scope: Scope = null): Promise<{ out: Json; isError: boolean }> {\n  try {\n    const a = (input ?? {}) as Json;\n",
     """/** Chain 805 (session 12410), window 3's hostile read A13: the tables a review link's question may not read, batteries
 * and storage (Samuel's ruling of 4 December 2026: no battery tool, page or finding is shown to a reviewer). */
export const CLOSED_TO_REVIEWER = /batter|storage|shoulder/i;
export const CLOSED_MESSAGE = "This table is not open to a review link. Say that this question is not answered here, and name no figure from it.";

/** The tables a call names: describe_table's and query's table, compare's two. */
export function tablesNamed(name: string, a: Json): string[] {
  const t = (x: unknown) => (x && typeof x === "object" && typeof (x as Json).table === "string" ? [String((x as Json).table)] : []);
  if (name === "compare") return [...t(a.a), ...t(a.b)];
  return t(a);
}

export async function runTool(name: string, input: unknown, scope: Scope = null, closed: RegExp | null = null): Promise<{ out: Json; isError: boolean }> {
  try {
    const a = (input ?? {}) as Json;
    if (closed) {
      if (tablesNamed(name, a).some((t) => closed.test(t))) return { out: { error: CLOSED_MESSAGE }, isError: true };
      if (name === "list_tables") {
        const out = await listTables(a, scope);
        const kept = (out.tables as Json[]).filter((r) => !closed.test(String(r.table)));
        return { out: { ...out, n_tables: kept.length, tables: kept }, isError: false };
      }
    }
"""),
])

edit("site/lib/chat/ask.ts", [
    ("  meter?: AskMeter };",
     "  meter?: AskMeter;\n  /** chain 805 (session 12410), hostile read A13: tables this question may not read (a review link's: CLOSED_TO_REVIEWER) */\n  closed?: RegExp };"),
    ("const outs = await Promise.all(plan.calls.map((c) => runTool(c.name, c.input, scope)));",
     "const outs = await Promise.all(plan.calls.map((c) => runTool(c.name, c.input, scope, opts.closed ?? null)));"),
    ("const outs = await Promise.all(blocks.map((b, i) => (slots[i] ? runTool(b.name, b.input, scope) : null)));",
     "const outs = await Promise.all(blocks.map((b, i) => (slots[i] ? runTool(b.name, b.input, scope, opts.closed ?? null) : null)));"),
])

edit("site/app/api/ask/route.ts", [
    ("""  if (!evaluation) {
    const rc = await reviewerCap(req, "ask");
    if (rc && !rc.ok) return NextResponse.json({ error: REFUSED.ask }, { status: 429, headers: { "Retry-After": String(rc.retryAfter), "Cache-Control": "no-store" } });
  }""",
     """  let reviewer = false;
  if (!evaluation) {
    const rc = await reviewerCap(req, "ask");
    if (rc && !rc.ok) return NextResponse.json({ error: REFUSED.ask }, { status: 429, headers: { "Retry-After": String(rc.retryAfter), "Cache-Control": "no-store" } });
    reviewer = rc !== null;
  }
  // chain 805 (session 12410), hostile read A13: a reviewer's question reads no battery or storage table
  const closedOpts = reviewer ? { closed: CLOSED_TO_REVIEWER } : {};"""),
    ('import { scopeOf } from "@/lib/chat/tools";', 'import { CLOSED_TO_REVIEWER, scopeOf } from "@/lib/chat/tools";'),
    ("const ledgerOpts = evaluation ? { step: EVAL_STEP, strictLedger: true, record: true } : {};",
     "const ledgerOpts = { ...(evaluation ? { step: EVAL_STEP, strictLedger: true, record: true } : {}), ...closedOpts };"),
])
print("ok")
