// Energy Research Warehouse (ERW) site, chain 985 (session 33065): a finished report read from its own text. The view draws what
// this returns and writes no word of the report itself, so the text on the page is the text that was read and judged.
// The markdown is the small part of it the reports use: "## n. Title", paragraphs, **bold**, `code`, numbered and dashed
// lists, tables, and marks in square brackets ("[a, S18]": worked out here, from page S18).

export type Inline =
  | { t: "text" | "bold" | "code" | "url"; s: string }
  | { t: "mark"; ids: string[] }              // "a", "S18", "T4", or the pattern "S.." the report explains its marks with
  | { t: "sections"; s: string };             // "sections 4, 5 and 9": each number goes to its section
export type Block =
  | { t: "p" | "h"; x: Inline[] }
  | { t: "ol" | "ul"; items: Inline[][] }
  | { t: "table"; head: string[]; rows: string[][] };
export type Section = { n: number; title: string; blocks: Block[] };
export type SourceLine = { id: string; x: Inline[]; plain: string };
export type SourceGroup = { title: string; lines: SourceLine[] };
export type ReportText = { title: string; geography: string; written: string; count: string; rule: string; sections: Section[]; sources: SourceGroup[] };

const TOKEN = /(\*\*[^*]+\*\*|`[^`]+`|\[(?:a|[ST](?:\d+|\.\.))(?:, (?:a|[ST]\d+))*\]|https?:\/\/[^\s)]*[^\s).,;]|\b[Ss]ections? \d+(?:(?:, | and )\d+)*)/;

export function inline(s: string): Inline[] {
  const out: Inline[] = [];
  s.split(TOKEN).forEach((p, i) => {
    if (!p) return;
    if (i % 2 === 0) out.push({ t: "text", s: p });
    else if (p.startsWith("**")) out.push({ t: "bold", s: p.slice(2, -2) });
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
    if (lead && !/^\*\*[^*]+[^.)*]\*\* /.test(l)) { out.push({ t: "h", x: [{ t: "text", s: lead[1].slice(2, -2) }] }); if (lead[2]) out.push({ t: "p", x: inline(lead[2]) }); continue; }
    out.push({ t: "p", x: inline(l) });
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
/** A thesis of chain 996's form: "## Page n. Title", cards under "####", and its references as "- S1 | title | address". */
export function readThesis(md: string): ReportText & { cards: Card[] } {
  const [top, ...parts] = md.replace(/\r\n/g, "\n").split(/^## /m), [title, meta] = top.trim().split("\n"), [geo, written, count, rule] = meta.split(" | ");
  const sections: Section[] = [], sources: SourceGroup[] = [], cards: Card[] = [];
  for (const p of parts) {
    const at = p.indexOf("\n"), name = p.slice(0, at).trim(), m = /^Page (\d+)\. (.*)$/.exec(name), lines = p.slice(at + 1).split("\n");
    if (name === "References") {
      const tables: SourceLine[] = [], pages: SourceLine[] = [];
      for (const l of lines) { const q = /^- ([ST]\d+) \| (.*)$/.exec(l); if (q) (q[1][0] === "T" ? tables : pages).push({ id: q[1], x: inline(q[2]), plain: q[2].replace(/`/g, "").split(" | ").filter((w) => !/^https?:|^retrieved /.test(w)).join(". ").replace(/ ; method .*$/, "") }); }
      sources.push({ title: "Tables of the Energy Research Warehouse", lines: tables }, { title: "Pages read", lines: pages }); continue;
    }
    const heads = lines.map((l) => l.replace(/^#{3,4} (.*)$/, "**$1**"));
    sections.push({ n: m ? Number(m[1]) : sections.length + 1, title: m ? m[2] : name.replace(/^Appendix\. /, ""), blocks: blocks(heads) });
    let edge = false;
    for (const l of lines) {
      if (/^### At the edge/.test(l)) edge = true;
      const h = /^#### (.*)$/.exec(l), last = cards[cards.length - 1];
      if (h) cards.push({ name: h[1], edge, tag: "", fields: [] });
      else if (last && /^\*.*\*$/.test(l) && !last.tag) last.tag = l.slice(1, -1);
      else if (last && l.startsWith("- **")) for (const f of l.slice(2).split(/ (?=\*\*[A-Z])/)) { const q = /^\*\*([^*]+)\.\*\* (.*)$/.exec(f); if (q) last.fields.push({ k: q[1], x: q[2] }); }
    }
  }
  return { title: title.replace(/^# /, ""), geography: geo.replace(/^Geography /, ""), written: written.replace(/^written /, ""), count: count.replace(/ sources cited$/, ""), rule, sections, sources, cards };
}
