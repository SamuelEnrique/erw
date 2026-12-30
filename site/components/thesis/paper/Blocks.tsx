// Chain 1012 (session 44119, 30 December 2026): the paper look's copy of ../reportview/Blocks.tsx as chain 1002 left it,
// reading lib/thesis/papermd.ts, the reader of the paper pages. ../reportview/Blocks.tsx is main's and reads main's reader,
// so the pages main already draws are drawn as before. When the look takes the tabs' place the two become one again.
// Energy Research Warehouse (ERW) site, chain 985 (session 33065): the words and tables of a finished report, drawn from its own
// text (lib/thesis/reportmd.ts). A mark is small, grey and raised; it is a plain link to its line in Sources (#S18), which the
// shell (Shell.tsx) opens. Nothing here is written by the page.
import { Fragment } from "react";
import { inline, numberOf, plain, type Block, type Inline } from "@/lib/thesis/papermd";

const MARK = "border-0 px-px font-sans text-xs font-normal text-muted! underline! decoration-rule! decoration-1! underline-offset-2! hover:text-accent!";
const INLINE_LINK = "border-0 text-ink! underline! decoration-rule! decoration-1! underline-offset-2! hover:text-accent!";

export function Words({ x, flat = false }: { x: Inline[]; flat?: boolean }) {
  return x.map((p, i) => {
    if (p.t === "bold") return <strong key={i} className="font-semibold">{p.s}</strong>;
    if (p.t === "code") return <code key={i} className="font-mono text-[0.95em]">{p.s}</code>;
    if (p.t === "url") return <a key={i} href={p.s} target="_blank" rel="noopener noreferrer" className="break-all text-xs">{p.s}</a>;
    if (p.t === "sections") return <Fragment key={i}>{p.s.split(/(\d+)/).map((q, j) => (j % 2 ? <a key={j} href={`#section-${q}`} className={INLINE_LINK}>{q}</a> : q))}</Fragment>;
    if (p.t !== "mark") return <Fragment key={i}>{p.s}</Fragment>;
    return (
      <span key={i} className={flat ? "font-sans text-xs text-muted" : "relative -top-[0.35em] ml-0.5 font-sans text-xs font-normal leading-none text-muted"} data-marks="1">
        {p.ids.map((id, j) => <Fragment key={id}>{j ? ", " : ""}{/^[ST]\d+$/.test(id) ? <a href={`#${id}`} data-src={id} className={MARK}>{id}</a> : <span data-src={id === "a" ? "a" : undefined}>{id}</span>}</Fragment>)}
      </span>
    );
  });
}

const isFigure = (c: string) => /^-?[\d,]+(\.\d+)?$/.test(plain(c));
/** One of the report's tables. A table of figures scrolls inside its frame on a phone, its first column in place; a table
 * of words becomes a list there, each cell under its column's name. */
export function ReportTable({ head, rows, name }: { head: string[]; rows: string[][]; name: string }) {
  const right = head.map((_, c) => { const v = rows.map((r) => r[c]).filter(Boolean); return c > 0 && v.length > 0 && v.filter(isFigure).length >= 0.75 * v.length; });
  const figures = right.filter(Boolean).length >= 0.5 * (head.length - 1);
  const wide = head.length > 6;
  const three = head.length === 3 && head[1] === "Status";      // the company tables share their columns' widths, so the five read as one
  const TD = figures ? "px-3 first:pl-0" : "px-3 first:pl-0 max-sm:block max-sm:border-0 max-sm:px-0 max-sm:py-0.5 max-sm:before:mr-1.5 max-sm:before:text-xs max-sm:before:text-muted max-sm:before:content-[attr(data-head)]";
  return (
    <div className={figures ? "overflow-x-auto" : ""} {...(figures ? { tabIndex: 0, role: "region", "aria-label": name } : {})}>
      <table className={`w-full border-collapse text-sm ${three ? "sm:table-fixed" : ""} ${figures ? "" : "max-sm:block"}`} style={figures ? { minWidth: wide ? 860 : 620 } : undefined} data-report-table={rows.length}>
        <caption className="sr-only">{name}</caption>
        <thead className={figures ? "" : "max-sm:sr-only"}><tr>{head.map((h, c) => <th key={c} scope="col" className={`px-3 py-2 first:pl-0 ${right[c] ? "text-right" : "text-left"}`} style={three ? { width: ["25%", "21%", "54%"][c] } : undefined}><Words x={inline(h)} /></th>)}</tr></thead>
        <tbody className={figures ? "" : "max-sm:block"}>
          {rows.map((r, i) => (
            <tr key={i} className={`border-b border-rule align-top ${figures ? "" : "max-sm:block max-sm:py-2.5"}`}>
              {r.map((c, k) => k === 0
                ? <th key={k} scope="row" className={`py-2 pr-3 text-left font-medium ${figures ? "" : "max-sm:block max-sm:py-0.5"}`}><Words x={inline(c)} flat={!plain(c)} /></th>
                : <td key={k} data-head={head[k]} className={`${TD} py-2 ${right[k] ? "text-right font-mono" : ""} ${c || figures ? "" : "max-sm:hidden"}`}><Words x={inline(c)} flat={!plain(c)} /></td>)}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

const cut = (x: Inline[]): [Inline[], Inline[]] => {
  if (x[0]?.t === "bold") return [[x[0]], x.slice(1)];
  if (x[0]?.t === "text") { const at = x[0].s.indexOf(": "); if (at > 0) return [[{ t: "text", s: x[0].s.slice(0, at + 1) }], [{ t: "text", s: x[0].s.slice(at + 2) }, ...x.slice(1)]]; }
  return [[], x];
};
function Numbered({ items }: { items: Inline[][] }) {
  const claim = items[0]?.[0]?.t === "bold";                    // a finding or a question: its sentence large, its text beside it
  return (
    <ol className="m-0 list-none border-t border-ink p-0">
      {items.map((x, i) => { const [a, b] = cut(x); return (
        <li key={i} className={`grid grid-cols-[24px_minmax(0,1fr)] gap-x-3 border-b border-rule ${claim ? "gap-y-2 py-5 lg:grid-cols-[24px_minmax(0,5fr)_minmax(0,7fr)] lg:gap-x-8" : "gap-y-0.5 py-3 lg:grid-cols-[24px_240px_minmax(0,1fr)] lg:gap-x-6"}`}>
          <span className={`font-mono text-sm text-muted ${claim ? "pt-1" : ""}`}>{i + 1}</span>
          <p className={claim ? "m-0 font-serif text-[20px] leading-snug" : "m-0 text-sm text-muted"} data-claim={claim ? "1" : undefined}>{claim ? (a[0] as { s: string }).s : <Words x={a} />}</p>
          <p className={`m-0 max-lg:col-start-2 ${claim ? "max-w-[68ch] text-base leading-relaxed" : "max-w-[72ch] text-sm leading-relaxed"}`}><Words x={b} /></p>
        </li>
      ); })}
    </ol>
  );
}

export function BlockView({ b, name }: { b: Block; name: string }) {
  if (b.t === "h") return <h3 className="m-0 mt-4 font-serif text-[20px] font-semibold leading-snug"><Words x={b.x} /></h3>;
  if (b.t === "p") return <p className="m-0 max-w-[72ch] text-base leading-relaxed"><Words x={b.x} /></p>;
  if (b.t === "table") return <ReportTable head={b.head} rows={b.rows} name={name} />;
  if (b.t !== "ol" && b.t !== "ul") return null;   // no other kind (lib/thesis/reportmd.ts); it lets the type check see the items
  if (b.t === "ol") return <Numbered items={b.items} />;
  return <ul className="m-0 flex max-w-[72ch] list-none flex-col gap-0 border-t border-ink p-0">{(b as { items: Inline[][] }).items.map((x, i) => <li key={i} className="border-b border-rule py-3 text-base leading-relaxed"><Words x={x} /></li>)}</ul>;
}
export { numberOf };
