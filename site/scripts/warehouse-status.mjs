// Energy Research Warehouse (ERW) site, chain 1010, item LIB-07: STATUS.md's table counts as the bundle carries them
// (scripts/build-content.mjs, warehouse_status), a function of the file's text so a test reads it without a build.
// warehouse/metadata/build_status.py writes the rows: "All", "Public" (the tables whose verdict is public) and, since
// this item, "Waiting, not shown" (flagged public, waiting for a publisher's permission or for its terms to be read),
// with the sentence that says how many of those wait for a read. A file written before this item has no such row and
// is read as it was; a file that cannot be read as a status file gives null, and the page then prints no count.

/** { generated, all, public, waiting? } from STATUS.md's text, or null. */
export function parseStatus(text) {
  const row = (label) => {
    const m = text.match(new RegExp(`^\\| ${label} \\| ([0-9,]+) \\| ([0-9,]+) \\|`, "m"));
    return m ? { tables: Number(m[1].replace(/,/g, "")), rows: Number(m[2].replace(/,/g, "")) } : null;
  };
  const gen = text.match(/^Generated (\d{4}-\d{2}-\d{2} \d{2}:\d{2}) UTC/m);
  const all = row("All"), pub = row("Public"), wait = row("Waiting, not shown");
  if (!all || !pub || !gen) return null;
  const out = { generated: `${gen[1]} UTC`, all, public: pub };
  if (wait) {
    const unread = text.match(/^[0-9,]+ more wait for a publisher's permission and are not shown \(([0-9,]+) of them for the publisher's terms to be read\)/m);
    out.waiting = { ...wait, unread: unread ? Number(unread[1].replace(/,/g, "")) : 0 };
  }
  return out;
}
