// Energy Research Warehouse (ERW) site, chain 985 (session 33065): a finished report read from its own text. The view draws what
// this returns and writes no word of the report itself, so the text on the page is the text that was read and judged.
// The markdown is the small part of it the reports use: "## n. Title", paragraphs, **bold**, `code`, numbered and dashed
// lists, tables, and marks in square brackets ("[a, S18]": worked out here, from page S18).
// Chain 1012 (session 44118, 30 December 2026): this file is the reader of the paper look (chain 1002's pages under
// components/thesis/paper). It began as lib/thesis/reportmd.ts and reads more than that file does: a mark inside bold words,
// marks of the press ("R3"), a picture's caption, a thesis in chain 996's form (readThesis), and a source's line set as a
// reader wants it (sourceLine). reportmd.ts is left as main has it, so the pages main already draws read as before. When the
// look takes the place of the tabs, the two files become one again.

export type Inline =
  | { t: "text" | "bold" | "code" | "url"; s: string }
  | { t: "mark"; ids: string[] }              // "a", "S18", "T4", or the pattern "S.." the report explains its marks with
  | { t: "sections"; s: string };             // "sections 4, 5 and 9": each number goes to its section
export type Block =
  | { t: "p" | "h"; x: Inline[] }
  | { t: "ol" | "ul"; items: Inline[][] }
  | { t: "table"; head: string[]; rows: string[][] };
export type Section = { n: number; title: string; blocks: Block[] };
const MONTH = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
/** A source's line as a reader wants it: a day in words, once, a publisher once, and no point after a point. */
export const sourceLine = (s: string) => s.replace(/\b(20\d\d)-(\d\d)(?:-(\d\d))?\b/g, (_, y, m, d) => `${d ? `${Number(d)} ` : ""}${MONTH[Number(m) - 1]} ${y}`).replace(/^(.*?)(\d{1,2} [A-Z][a-z]+ 20\d\d)(.*?), \2\.?$/, "$1$2$3").replace(/^(.+?)([.,:]) \1(?=[.,:]|$)/, "$1").replace(/^([^,]+), (Form \S+|Exhibit [\d.]+) of \1(?:'s?)?/, "$1, $2").replace(/[,;.]?\s*[Mm]ethod at\s*$/, "").replace(/,\s*$/, "").replace(/\.+$/, (q) => (/(Inc|Corp)\.+$/.test(s) ? "." : q ? "" : q));
export type SourceLine = { id: string; x: Inline[]; plain: string };
export type SourceGroup = { title: string; lines: SourceLine[] };
export type ReportText = { title: string; geography: string; written: string; count: string; rule: string; sections: Section[]; sources: SourceGroup[] };

const TOKEN = /(\*\*[^*]+\*\*|`[^`]+`|\[(?:a|[STR](?:\d+|\.\.))(?:, (?:a|[STR]\d+))*\]|https?:\/\/[^\s)]*[^\s).,;]|\b[Ss]ections? \d+(?:(?:, | and )\d+)*)/;

export function inline(s: string): Inline[] {
  const out: Inline[] = [];
  s.split(TOKEN).forEach((p, i) => {
    if (!p) return;
    if (i % 2 === 0) out.push({ t: "text", s: p });
    else if (p.startsWith("**")) out.push(...(/\[(?:a|[STR]\d)/.test(p) ? inline(p.slice(2, -2)).map((q): Inline => (q.t === "text" ? { t: "bold", s: q.s } : q)) : [{ t: "bold" as const, s: p.slice(2, -2) }]));      // a mark inside bold words is a mark
    else if (p.startsWith("`")) out.push({ t: "code", s: p.slice(1, -1) });
    else if (p.startsWith("[")) {
      // the space before a mark is the text's, not the page's: a raised mark stands against its figure
      const last = out[out.length - 1];
      if (last?.t === "text") last.s = last.s.replace(/ $/, "");
      out.push({ t: "mark", ids: p.slice(1, -1).split(", ") });
    } else if (p.startsWith("http")) out.push({ t: "url", s: p });
    else if (Number(/\d+/.exec(p)?.[0]) > 12) out.push({ t: "text", s: p });   // "section 303" is a law's, not this report's
    else out.push({ t: "sections", s: p });
  });
  return out;
}
/** The text alone: no marks, no asterisks. */
export const plain = (s: string) => inline(s).map((p) => (p.t === "mark" ? "" : p.s)).join("").trim();
/** The number a table's cell opens with ("16.06 on 1 October" is 16.06), or null. */
export const numberOf = (cell: string): number | null => { const m = /^-?\d[\d,]*(?:\.\d+)?/.exec(plain(cell)); return m ? Number(m[0].replace(/,/g, "")) : null; };

const cells = (l: string) => l.replace(/^\|/, "").replace(/\|\s*$/, "").split("|").map((c) => c.trim());

function blocks(lines: string[]): Block[] {
  const out: Block[] = [];
  for (let i = 0; i < lines.length; i += 1) {
    const l = lines[i];
    if (!l.trim()) continue;
    if (l.startsWith("|")) {
      const head = cells(l), rows: string[][] = [];
      for (i += 2; i < lines.length && lines[i].startsWith("|"); i += 1) rows.push(cells(lines[i]));
      i -= 1;
      out.push({ t: "table", head, rows });
      continue;
    }
    const li = /^(?:(\d+)\.|-) /.exec(l);
    if (li) {
      const t = li[1] ? "ol" : "ul", last = out[out.length - 1], item = inline(l.slice(li[0].length));
      if (last?.t === t) last.items.push(item); else out.push({ t, items: [item] });
      continue;
    }
    const lead = /^(\*\*[^*]+\*\*)(?: (.*))?$/.exec(l);      // a paragraph that opens in bold: its heading, then its text
    if (lead && !/^\*\*[^*]+[^.)*]\*\* /.test(l)) { out.push({ t: "h", x: /\[(?:a|[STR]\d)/.test(lead[1]) ? inline(lead[1].slice(2, -2)) : [{ t: "text", s: lead[1].slice(2, -2) }] }); if (lead[2]) out.push({ t: "p", x: inline(lead[2]) }); continue; }
    const fig = /^!\[(.+)\]\([^)]+\)$/.exec(l);        // a picture the thesis was written beside: its caption, for the pages draw it anew
    out.push({ t: "p", x: inline(fig ? `Figure: ${fig[1]}` : l) });
  }
  return out;
}

export function readReport(md: string): ReportText {
  const [top, ...parts] = md.replace(/\r\n/g, "\n").split(/^## /m);
  const [title, meta] = top.trim().split("\n");
  const [geo, written, count, rule] = meta.split(" | ");
  const sections: Section[] = [], sources: SourceGroup[] = [];
  for (const p of parts) {
    const at = p.indexOf("\n"), m = /^(\d+)\. (.*)$/.exec(p.slice(0, at).trim());
    if (!m) throw new Error(`a section with no number: ${p.slice(0, at)}`);
    const lines = p.slice(at + 1).split("\n");
    if (m[2] !== "References") { sections.push({ n: Number(m[1]), title: m[2], blocks: blocks(lines) }); continue; }
    sections.push({ n: Number(m[1]), title: m[2], blocks: [] });
    for (const l of lines) {
      const s = /^- ([ST]\d+)\. (.*)$/.exec(l);
      if (s) sources[sources.length - 1].lines.push({ id: s[1], x: inline(s[2]), plain: s[2].replace(/`/g, "").replace(/\s*https?:\/\/\S+/g, "").replace(/ \(read through\)?.*$/, "") });
      else if (l.trim()) sources.push({ title: l.trim(), lines: [] });
    }
  }
  return { title: title.replace(/^# /, ""), geography: geo.replace(/^Geography /, ""), written: written.replace(/^written /, ""), count: count.replace(/ sources cited$/, ""), rule, sections, sources };
}

/** A company's card in a thesis: "#### Name", a line in italics, then its fields. */
export type Card = { name: string; edge: boolean; tag: string; fields: { k: string; x: string }[] };
/** a belief of the last chain of the argument: what it is, what supports it, what stands against it, what would settle it */
export type Held = { id: string; say: string; settle: string; for: string; against: string };
/** A thesis of chain 996's form: "## Page n. Title", cards under "####", and its references as "- S1 | title | address". */
export function readThesis(md: string): ReportText & { cards: Card[]; beliefs: Held[] } {
  const [top, ...parts] = md.replace(/\r\n/g, "\n").split(/^## /m), [title, meta] = top.trim().split("\n"), [geo, written, count, rule] = meta.split(" | ");
  const sections: Section[] = [], sources: SourceGroup[] = [], cards: Card[] = [], beliefs: Held[] = [];
  for (const p of parts) {
    const at = p.indexOf("\n"), name = p.slice(0, at).trim(), m = /^Page (\d+)\. (.*)$/.exec(name), lines = p.slice(at + 1).split("\n");
    if (name === "References") {
      const tables: SourceLine[] = [], pages: SourceLine[] = [], press: SourceLine[] = [];
      for (const l of lines) { const q = /^- \*\*([STR]\d+)\*\* (.*)$/.exec(l) ?? /^- ([ST]\d+) \| (.*)$/.exec(l); if (q) (q[1][0] === "T" ? tables : q[1][0] === "R" ? press : pages).push({ id: q[1], x: inline(q[2]), plain: q[2].replace(/`/g, "").replace(/ (https?:\S+)/, " | $1").replace(/, (20\d\d(?:-\d\d){0,2})\. \|/, ", $1 |").split(" | ").filter((w) => !/^https?:|^retrieved /.test(w)).join(". ").replace(/ ; method .*$/, "") }); }
      sources.push({ title: "Tables of the Energy Research Warehouse", lines: tables }, { title: "Pages read", lines: pages }); if (press.length) sources.push({ title: "What the press reported", lines: press }); continue;
    }
    const heads = lines.map((l) => l.replace(/^#{3,4} (.*)$/, "**$1**"));
    sections.push({ n: m ? Number(m[1]) : sections.length + 1, title: m ? m[2] : name.replace(/^Appendix\. /, ""), blocks: blocks(heads) });
    // a full card: a bold name with its place and year, then one line of "*Field:* words"; a short one: its product, why it is at the edge, its money
    for (let i = 0, edge = false; i < lines.length; i++) {
      const full = /^\*\*(.+?)\*\* \((.*)\)\s*$/.exec(lines[i]), short = /^\*\*(.+?)\.\*\* (.*)$/.exec(lines[i]), next = lines[i + 1] ?? "";
      // (version 7 gives a card only the fields the page before it does not: any field may come first)
      if (full && /^\*[A-Z][^*]*:\*/.test(next)) cards.push({ name: full[1], edge: false, tag: full[2], fields: cut(next) });
      else if (short && next.startsWith("Why at the edge:")) {
        const [why, now] = next.trim().split(/ Status(?=, date:|, \d)/), money = (lines[i + 2] ?? "").trim();
        cards.push({ name: short[1], edge: true, tag: why.replace(/^Why at the edge: /, ""), fields: [{ k: "Product", x: short[2].trim() }, ...(now ? [{ k: "Status", x: now.replace(/^, (date: )?[^:]*?: ?/, "") }] : []), ...(money ? [{ k: "Money", x: money.replace(/^Money: /, "") }] : [])] });
      }
      // from version 3 on the edge is a table: name, what it does, why it is at the edge, the day of its status line, its marks
      const side = /^\| (.+?) \| (.+?) \| (.+?) \| ([^|]*?) \| ?([^|]*?) ?\|$/.exec(lines[i]);
      if (side && edge && !/^(-+|Company at the edge)$/.test(side[1])) cards.push({ name: side[1].replace(/ \(called .*\)$/, ""), edge: true, tag: side[3], fields: [{ k: "Product", x: `${side[2]} ${side[5]}`.trim() }, ...(/^20\d\d/.test(side[4]) ? [{ k: "Day", x: side[4] }] : [])] });
      if (/^\| Company at the edge \|/.test(lines[i])) edge = true; else if (!lines[i].startsWith("|")) edge = false;
      const row = /^\| ([DV]\d) \| (.+?) \| (.+?) \|$/.exec(lines[i]), two = /^- \*\*([DV]\d),[^*]*?[Ff]or:\*\* (.*?) \*\*Against:\*\* (.*)$/.exec(lines[i]);
      if (row) beliefs.push({ id: row[1], say: row[2], settle: row[3], for: "", against: "" });
      if (two) { const q = beliefs.find((h) => h.id === two[1]); if (q) { q.for = two[2].replace(/ \(page \d+\)/g, ""); q.against = two[3].replace(/ \(page \d+\)/g, ""); } }
    }
  }
  return { title: title.replace(/^# /, ""), geography: geo.replace(/^Geography /, ""), written: written.replace(/^written /, ""), count: count.replace(/ sources cited$/, ""), rule, sections, sources, cards, beliefs };
}
/** "*Product:* ... *Status, 2026-04-16:* ... [S1, S2]": the fields in order, the marks of the line as its last field */
function cut(l: string): Card["fields"] {
  const marks = /\s*(\[[ST]\d[^\]]*\])\.?\s*$/.exec(l), body = marks ? l.slice(0, marks.index) : l, out: Card["fields"] = [];
  for (const q of body.split(/(?=\*[A-Z][^*]{2,60}:\* )/)) { const m = /^\*([^*]+):\* ([\s\S]*)$/.exec(q.trim()); if (m) out.push({ k: m[1], x: m[2].trim() }); }
  if (marks) out.push({ k: "Sources", x: marks[1] });
  return out;
}
