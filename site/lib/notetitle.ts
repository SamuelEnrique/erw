// Energy Research Warehouse (ERW) site, session 13508 (chain 805, first-visit /data FD33): a method note's title, its
// first "# " heading, for the data page's list and the method page's tab, so the two name a note alike. Import-free, so a
// page that reads it reaches nothing else.
// Session 30033 (chain 970, row C990-23): as a reader reads it. A note's heading also names its table, its file, its
// address or the session that wrote it, in brackets or after a colon, for whoever keeps the warehouse: the list printed
// them, backticks and all. They are left out of the title; the note itself keeps its heading whole.
const KEEPERS = /\s*\((?=[^()]*(?:`|platform tool|\bsession \d|site\/|warehouse\/|docs\/|\.json)|(?:[^()]* )?\/[a-z])[^()]*\)/g;

export function noteTitle(md: string): string {
  const m = md.match(/^#\s+(.+)$/m);
  if (!m) return "";
  return m[1].replace(KEEPERS, "").replace(/:\s*`[^`]+`(?:, `[^`]+`)*\s*$/, "").replace(/`/g, "").replace(/\?:\s*method$/, "?").trim();
}
