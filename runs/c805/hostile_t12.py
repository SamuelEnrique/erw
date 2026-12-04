"""Chain 805 (session 12410), hostile read T12: the content bundle carries each table's publishers as the license record
resolves them through the tables it derives from (warehouse/metadata/license_tables.csv); the Thesis source line reads
them, so a derived table (interconnection_durations_summary) names Berkeley Lab. Run from the repository root."""
from pathlib import Path


def edit(path, reps):
    p = Path(path)
    s = p.read_text(encoding="utf-8")
    for a, b in reps:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    assert chr(0x2014) not in s
    p.write_text(s, encoding="utf-8")


edit("site/scripts/build-content.mjs", [
    ("// Session 471: each publisher's verdict (warehouse/metadata/license_verdicts.csv,",
     "// Session 12410 (chain 805, window 3's hostile read T12): each table's publishers as the license record resolves them,\n"
     "// through the tables a derived table is computed from (warehouse/metadata/license_tables.csv, scripts/licenses.py), for\n"
     "// the source line of a Thesis chart drawn from an ERW table. Publishers are separated by \";\" in the file.\n"
     "function tablePublishers() {\n"
     "  const file = path.join(repo, \"warehouse\", \"metadata\", \"license_tables.csv\");\n"
     "  if (!fs.existsSync(file)) return {};\n"
     "  const [head, ...rows] = csvRows(read(file));\n"
     "  const t = head.indexOf(\"table\"), p = head.indexOf(\"publishers\");\n"
     "  return Object.fromEntries(rows.filter((r) => r[t] && r[p]).map((r) => [r[t], r[p].split(\";\").map((x) => x.trim()).filter(Boolean)]));\n"
     "}\n\n"
     "// Session 471: each publisher's verdict (warehouse/metadata/license_verdicts.csv,"),
    ("  license_verdicts: licenseVerdicts(),\n  methods,\n",
     "  license_verdicts: licenseVerdicts(),\n  table_publishers: tablePublishers(),   // session 12410\n  methods,\n"),
])

edit("site/lib/markdown.ts", [
    ("  license_verdicts?: { key: string; verdict: string; if_commercial: string; note: string }[];\n",
     "  license_verdicts?: { key: string; verdict: string; if_commercial: string; note: string }[];\n"
     "  // session 12410: each table's publishers through its parents (warehouse/metadata/license_tables.csv). Absent in a bundle built before\n"
     "  table_publishers?: Record<string, string[]>;\n"),
])

edit("site/lib/thesis/cells.ts", [
    ("""/** The outside publishers an ERW table is read from, in the registry's order, each once (warehouse/metadata/sources.csv). */
export function publishersOf(table: string, sources: readonly { source: string; publisher: string; tables?: string }[] = DOCS.sources): string[] {
  const out: string[] = [];""",
     """/** The outside publishers an ERW table is read from: the license record's, which follows a derived table to the tables
 * it is computed from (warehouse/metadata/license_tables.csv); else the registry's rows that name the table, each once. */
export function publishersOf(table: string, sources: readonly { source: string; publisher: string; tables?: string }[] = DOCS.sources,
  record: Record<string, string[]> | undefined = sources === DOCS.sources ? DOCS.table_publishers : undefined): string[] {
  const held = (record?.[table] ?? []).filter((p) => !/^(ERW|Energy Research Warehouse)/.test(p));
  if (held.length) return held;
  const out: string[] = [];"""),
])
print("ok")
