// Chain 630 (part D1): the variables of each table a method note documents, from the codebook's metadata
// (warehouse/metadata/variables/, drawn into site/data/codebook_methods.json by warehouse/codebook/build_docs.py --site).
// Public tables only. At 768 px and wider a table; narrower, one block a column, so the page never scrolls sideways.
import codebook from "@/data/codebook_methods.json";
import { withoutRepoText } from "@/lib/repolinks";

type Entry = { table: string; row: string; read: string; columns: [string, string, string, string, string][] };
const BOOK = codebook as unknown as Record<string, Entry[]>;

export function codebookFor(slug: string): Entry[] {
  return BOOK[slug] ?? [];
}

/** Chain 800, session 13012 (P8): `full` false (a reviewer's form of a method note, lib/fullpaths.ts) writes every address
 *  of the repository in the codebook (a derived table's source_url) as the file's path (lib/repolinks.ts). */
export function Codebook({ slug, full = true }: { slug: string; full?: boolean }) {
  const raw = codebookFor(slug);
  const entries = full ? raw : raw.map((e) => ({ ...e, row: withoutRepoText(e.row), columns: e.columns.map((c) => c.map(withoutRepoText) as Entry["columns"][number]) }));
  if (!entries.length) return null;
  return (
    <section className="mt-10" aria-labelledby="codebook-heading" data-codebook>
      <h2 id="codebook-heading" className="mb-2 border-b border-rule pb-1 text-xl">Variables</h2>
      {entries.map((e) => (
        <div key={e.table} className="mb-8" data-codebook-table={e.table}>
          <h3 className="mt-6 mb-1 text-base font-semibold">
            <code className="font-mono">{e.table}</code>
          </h3>
          {/* chain 805, session 13512 (laptop audit LB24): the row sentence held to the measure */}
          {e.row ? <p className="mb-2 max-w-[68ch] text-sm">{e.row}</p> : null}
          {/* chain 800 (session 13052, look B, Samuel's choice of 5 December 2026): drawn as the look parts' CostTable draws
              a table (docs/brand.md, section 5): no cell edges and no header band; one ink rule under the header, rule-colored
              lines between rows, none after the last; the name, the first column, the one bold one. Written here rather than
              with CostTable, whose header is words only: the Values header keeps its hover (the day the values were read). */}
          <table className="hidden w-full border-collapse text-sm leading-[1.5] text-ink md:table">
            <thead>
              <tr className="h-[34px] border-b border-ink text-left">
                <th scope="col" className="pb-1.5 pr-6 align-bottom text-xs font-normal text-muted">Name</th>
                <th scope="col" className="pb-1.5 pr-6 align-bottom text-xs font-normal text-muted">Label</th>
                <th scope="col" className="pb-1.5 pr-6 align-bottom text-xs font-normal text-muted">Unit</th>
                <th scope="col" className="pb-1.5 pr-6 align-bottom text-xs font-normal text-muted">Type</th>
                <th scope="col" className="pb-1.5 align-bottom text-xs font-normal text-muted">
                  <span title={e.read ? `Read from the table on ${e.read}` : undefined}>Values</span>
                </th>
              </tr>
            </thead>
            <tbody>
              {e.columns.map(([name, label, unit, type, values], k) => (
                <tr key={name} className={`h-[34px] align-top ${k === e.columns.length - 1 ? "" : "border-b border-rule"}`}>
                  <td className="whitespace-nowrap py-1.5 pr-6 font-semibold"><code className="font-mono [overflow-wrap:normal]">{name}</code></td>
                  <td className="py-1.5 pr-6">{label}</td>
                  <td className="py-1.5 pr-6">{unit}</td>
                  <td className="py-1.5 pr-6">{type}</td>
                  <td className="py-1.5 [overflow-wrap:anywhere]">{values}</td>
                </tr>
              ))}
            </tbody>
          </table>
          <dl className="md:hidden">
            {e.columns.map(([name, label, unit, type, values]) => (
              <div key={name} className="border-t border-rule py-2 text-sm">
                <dt>
                  <code className="font-mono">{name}</code>
                  <span className="ml-2 text-xs">{[type, unit && unit !== "none" ? unit : ""].filter(Boolean).join(", ")}</span>
                </dt>
                <dd>{label}</dd>
                {values ? <dd className="[overflow-wrap:anywhere] text-xs">{values}</dd> : null}
              </div>
            ))}
          </dl>
        </div>
      ))}
    </section>
  );
}
