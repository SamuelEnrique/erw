// Chain 820 (session 12801, the personal laptop): the look parts (docs/reviews/scv-2026-12-04/look-parts.md).
// CostTable: the brand's table (docs/brand.md, section 5). Rows 34 px tall; one dark rule under the header, light rules
// between rows; no outer border and no colored header band; numbers right-aligned in mono; the first column the only
// bold one, and held in place while the table scrolls sideways inside its own box at phone width. A cell the warehouse
// does not hold says "not held" in the captions grey, never a dash or a zero.
import type { ReactNode } from "react";

export type CostColumn = {
  key: string;
  /** the header, sentence case, with its unit once ("Market energy, USD/MWh") */
  label: string;
  /** a column of figures: right-aligned, mono */
  numeric?: boolean;
};

export type CostRow = {
  key: string;
  /** a value a column; a number is written with fmt, null is "not held" */
  cells: Record<string, ReactNode | number | null>;
  /** on fog: the row the page is about */
  highlight?: boolean;
  /** words in place of the figures: one cell across every column after the first ("Capacity charges: no public figure") */
  wide?: ReactNode;
};

export type CostTableProps = {
  columns: CostColumn[];
  rows: CostRow[];
  /** the table's name for a screen reader and for its scroll box ("Cost by grid") */
  caption: string;
  /** a total row, with the ink rule above it */
  total?: CostRow;
  /** how a number is written; two decimals by default */
  fmt?: (v: number, column: string) => string;
  /** the source line under the table */
  source?: ReactNode;
};

export const ROW_HEIGHT = 34;
const two = (v: number) => v.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });

function cell(v: ReactNode | number | null | undefined, col: CostColumn, fmt: (v: number, c: string) => string) {
  if (v === null || v === undefined) return <span className="font-sans! text-muted">not held</span>;  // session 12821: words, though `.brand-a tbody td.text-right span` sets a figure cell's spans in mono
  if (typeof v === "number") return fmt(v, col.key);
  return v;
}

export function CostTable({ columns, rows, caption, total, fmt = two, source }: CostTableProps) {
  const row = (r: CostRow, kind: "body" | "total", last: boolean) => (
    <tr key={r.key} data-row={kind} className={`h-[34px] ${kind === "total" ? "border-t border-ink" : last ? "" : "border-b border-rule"} ${r.highlight ? "bg-paper" : ""}`}>
      {(r.wide !== undefined ? columns.slice(0, 1) : columns).map((c, i) => {
        const first = i === 0;
        const pos = first ? `sticky left-0 z-[1] ${r.highlight ? "bg-paper" : "bg-surface"}` : "";
        // figures on one line; words wrap, the first column at most 32 characters wide, so on a phone it never fills the box
        // session 12820, from window 3's pictures of look B: the brand's stylesheet set the first column to 5.5em
        // (`.brand-a table th[scope="row"]:first-child`) and `.brand-a .font-sans` to weight 400, both outranking a
        // class, so the first column wrapped to six lines and was not bold. Its widths now carry Tailwind's important
        // mark (12 characters on a phone, 24 wider, 32 at most), and it takes no font-sans (the table is sans already).
        const type = c.numeric ? `whitespace-nowrap text-right font-mono ${kind === "total" ? "font-medium" : "font-normal"}` : `text-left ${first ? "min-w-[12ch]! sm:min-w-[24ch]! max-w-[32ch]" : "font-sans min-w-[16ch]"}`;
        const weight = first ? "font-semibold" : "";
        return first
          ? <th key={c.key} scope="row" className={`py-1.5 pr-6 ${type} ${weight} ${pos}`}>{cell(r.cells[c.key], c, fmt)}</th>
          : <td key={c.key} className={`py-1.5 pl-6 ${type}`}>{cell(r.cells[c.key], c, fmt)}</td>;
      })}
      {/* chain 800, session 13130 (laptop audit LA67): the words across the figures' columns keep the brand's measure, at
          most 68 characters a line, inside a cell as wide as the table (a max-width on the cell itself is not held by a table) */}
      {r.wide !== undefined ? <td colSpan={columns.length - 1} data-wide="1" className="min-w-[24ch] py-1.5 pl-6 text-left font-sans"><div data-wide-measure="1" className="max-w-[68ch]">{r.wide}</div></td> : null}
    </tr>
  );
  return (
    <div data-look="cost-table">
      <div role="region" aria-label={caption} tabIndex={0} data-scroll-focus="1" className="overflow-x-auto">
        <table className="min-w-full border-collapse text-sm leading-[1.5] text-ink">
          <caption className="sr-only">{caption}</caption>
          <thead>
            <tr className="h-[34px] border-b border-ink">
              {columns.map((c, i) => (
                <th key={c.key} scope="col" className={`pb-1.5 pt-0 align-bottom text-xs font-normal text-muted ${i === 0 ? "sticky left-0 z-[1] bg-surface pr-6 text-left" : `pl-6 ${c.numeric ? "text-right" : "text-left"}`}`}>{c.label}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {rows.map((r, k) => row(r, "body", k === rows.length - 1 && !total))}
            {total ? row(total, "total", true) : null}
          </tbody>
        </table>
      </div>
      {source ? <p data-source="1" className="mb-0 mt-2 max-w-[68ch] text-xs text-muted">{source}</p> : null}
    </div>
  );
}
