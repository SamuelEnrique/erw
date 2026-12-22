"""Chain 990: chain 985's audit.mjs with four additions (run once; kept so the change can be read).

a finger's tap on the charts at 390 px, the page's visible text saved for the fresh readers, the marks of unfinished text
(TELLS) with the words around each, and the words around each "license needed".
"""
import os
import sys

p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audit.mjs")
s = open(p, encoding="utf-8").read()


def sub(old, new):
    global s
    n = s.count(old)
    if n != 1:
        sys.exit(f"{n} matches of: {old[:80]}")
    s = s.replace(old, new)


sub("// Energy Research Warehouse (ERW), chain 985 (session 33000): the launch audit's measure of each page.",
    "// Energy Research Warehouse (ERW), chain 985 (session 33000), extended by chain 990 (session 35000): the launch audit's\n"
    "// measure of each page.")
sub("node docs/state/c985/tools/audit.mjs", "node docs/state/c990/tools/audit.mjs")
sub("// changed (a DOM change, or a :hover style on a mark). It says a chart answered, not that the answer is right.",
    "// changed (a DOM change, or a :hover style on a mark). It says a chart answered, not that the answer is right.\n"
    "// Chain 990: at 390 px the same charts are tapped with a finger (touch events, read 700 ms after the lift); the visible\n"
    "// text is saved to <page>_<width>.txt; marks of unfinished text (TELLS) and each \"license needed\" are kept with the\n"
    "// words around them.")
sub("  const count = (re) => (text.match(re) || []).length;",
    "  const count = (re) => (text.match(re) || []).length;\n"
    "  const around = (re, n = 12) => [...text.matchAll(re)].slice(0, n).map((m) => text.slice(Math.max(0, m.index - 60), m.index + m[0].length + 60).replace(/\\s+/g, \" \"));\n"
    "  const TELLS = { stars: /\\*\\*/g, undefinedWord: /\\bundefined\\b|\\bNaN\\b|\\[object Object\\]|\\bnull\\b/g, path: /\\b(?:docs|site|warehouse|runs)\\/[\\w./-]+/g, session: /\\b(?:session|chain) \\d{2,5}\\b/gi, notRead: /\\bnot read\\b|could not be read|no answer from/gi, todo: /\\bTODO\\b|\\bTBD\\b|lorem ipsum|placeholder|coming soon/gi, table: /\\b[a-z0-9]+(?:_[a-z0-9]+){1,}\\b/g, code: /\\b(?:HB_|LZ_|TH_|DLAP_)[A-Z0-9_-]+/g };\n"
    "  const tells = {}; for (const [k, re] of Object.entries(TELLS)) { const n = count(re); if (n) tells[k] = { n, eg: around(re, 5) }; }")
sub("    checked: document.querySelectorAll",
    "    tells, licenseAt: around(/license needed/gi, 20), text, internal: /internal view/i.test(text),\n    checked: document.querySelectorAll")
sub("const list = (only ?? PAGES)", '''async function tap(h) {
  const n = Math.min(4, await h.evaluate(`${CHARTS}.length`));
  const rows = [];
  await h.send("Emulation.setTouchEmulationEnabled", { enabled: true, maxTouchPoints: 1 });
  for (let i = 0; i < n; i += 1) {
    const box = await h.evaluate(`(() => { const e = ${CHARTS}[${i}]; if (!e) return null; e.scrollIntoView({ block: "center" }); const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: Math.min(r.width, innerWidth - r.left), h: Math.min(r.height, innerHeight) }; })()`);
    if (!box) continue;
    const before = await h.evaluate("document.body.innerText + document.querySelectorAll('body *').length");
    let answers = false;
    for (const [fx, fy] of [[0.45, 0.5], [0.7, 0.6]]) {
      const x = Math.max(1, box.x + box.w * fx), y = Math.max(1, box.y + box.h * fy);
      await h.send("Input.dispatchTouchEvent", { type: "touchStart", touchPoints: [{ x, y }] });
      await h.sleep(60);
      await h.send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] });
      await h.sleep(700);
      if (await h.evaluate("document.body.innerText + document.querySelectorAll('body *').length") !== before) { answers = true; break; }
    }
    rows.push({ i, answers });
    if (await h.evaluate("location.href") !== h.auditAt) { rows[i].left = true; break; }
  }
  await h.send("Emulation.setTouchEmulationEnabled", { enabled: false });
  await h.evaluate("scrollTo(0, 0)").catch(() => {});
  return rows;
}

const list = (only ?? PAGES)''')
sub('''        if (name === "1280") row.hover = await hover(h);
''', '')
sub("        fs.writeFileSync(`${f}_full.jpg`, Buffer.from(full.data, \"base64\"));",
    "        fs.writeFileSync(`${f}_full.jpg`, Buffer.from(full.data, \"base64\"));\n"
    "        fs.writeFileSync(`${f}.txt`, read.text); delete row.text;\n"
    "        h.auditAt = await h.evaluate(\"location.href\");\n"
    "        if (name === \"1280\") row.hover = await hover(h); else row.tap = await tap(h);")
sub("hover ${(row.hover ?? []).filter((r) => r.answers).length} lic",
    "answer ${(row.hover ?? row.tap ?? []).filter((r) => r.answers).length} lic")
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("audit.mjs extended")
