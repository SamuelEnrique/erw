// Energy Research Warehouse (ERW) site, session 13508 (chain 805, first-visit /data FD33): a method note's title, its
// first "# " heading, for the data page's list and the method page's tab, so the two name a note alike. Import-free, so a
// page that reads it reaches nothing else.

export function noteTitle(md: string): string {
  const m = md.match(/^#\s+(.+)$/m);
  return m ? m[1].trim() : "";
}
