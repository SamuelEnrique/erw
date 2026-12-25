// Energy Research Warehouse (ERW) site, chain 1002 (session 44100): the AI power thesis in full (chain 998), read for the page "Full text". Its
// headings are "## 1. Title" and "## Annex A. Title", with two paragraphs before the first: here each becomes a numbered section of the form
// reportmd.ts reads, and not a word is changed. The sources of the composed pages, which are newer, are laid over the text's own list.
import { inline, readThesis, type ReportText, type SourceLine } from "./reportmd";

export type Cited = { id: string; title: string; publisher: string; url: string };
export function readAip(md: string, cited: Cited[], opening: string): ReportText {
  const text = md.replace(/\r\n/g, "\n"), at = text.indexOf("\n## "), [title, , meta, , ...first] = text.slice(0, at).split("\n");
  let n = 0;
  const body = text.slice(at + 1).replace(/^## (?!References)(.*)$/gm, (_, h: string) => { n += 1; return `## Page ${n}. ${h.replace(/^\d+\. /, "")}`; });
  const r = readThesis(`${title}\n${meta}\n\n## Page 0. ${opening}\n${first.join("\n")}\n${body}`), kept = new Map<string, SourceLine>(r.sources.flatMap((g) => g.lines).map((l) => [l.id, l]));
  // a line only the full text cites is kept as that text writes it, so that every mark of the page opens one
  for (const [, id, s] of text.matchAll(/^- ([ST]\d+)\. (.*)$/gm)) if (new RegExp(`\\[[^\\]]*\\b${id}\\b`).test(text)) kept.set(id, { id, x: inline(s), plain: s.replace(/`/g, "").replace(/\s*https?:\/\/\S+$/, "").replace(/[.\s]+$/, "") });
  for (const q of cited) {
    // the publisher once: not again where the title opens with its name, and the public file's own publisher for a table of ours
    const by = q.publisher.replace(/^Energy Research Warehouse, from /, ""), head = by && !q.title.toLowerCase().startsWith(by.split(",")[0].toLowerCase()) ? `${by}: ${q.title}` : q.title, line = head.replace(/[.\s]+$/, "");
    kept.set(q.id, { id: q.id, x: inline(`${line}. ${q.url}`), plain: line });
  }
  const all = [...kept.values()].sort((a, b) => Number(a.id.slice(1)) - Number(b.id.slice(1)));
  return { ...r, sources: [{ title: "Tables of the Energy Research Warehouse", lines: all.filter((l) => l.id[0] === "T") }, { title: "Pages read", lines: all.filter((l) => l.id[0] === "S") }], count: String(all.length) };
}
