// Session 30010 (chain 970; Samuel's ruling Q1 of 21 December 2026): what the utilities' own SEC filings say of data
// centers, and who has signed one customer of a gigawatt, on /datacenters?view=grids. The spec and the choice of lines are
// chain 980's (docs/state/c980/large_load/spec_grid_view.md). Everything is read from data/datacenter/utility_filings.json,
// written whole by warehouse/derived/utility_filings_view.py. No figure is added to another, here or there. Every figure
// carries its key, llf|<row id>|mw, which scripts/check-values.mjs reads again from the public file's own row.
import { Fragment } from "react";
import { Num } from "@/components/Num";
import { SiteLink as Link } from "@/components/SiteLink";
import { Fold, ToolSection, ToolTable } from "@/components/tool/ToolPage";
import fileJson from "@/data/datacenter/utility_filings.json";
import rulesJson from "@/data/siting/large_load_rules.json";
import { FILING_GRIDS, STAGE_HEADS, dayMonth, rulesOf, shortRule, type FilingLine, type FilingsFile, type RuleName } from "@/lib/datacenter/filings";

const FILE = fileJson as unknown as FilingsFile;
const RULES = (rulesJson as unknown as { rules: RuleName[] }).rules;
const BY = new Map([...FILE.lines, ...FILE.parts].map((l) => [l.id, l]));
const lines = (ids: string[]) => ids.map((id) => BY.get(id)).filter((l): l is FilingLine => Boolean(l));
const whole = (v: number) => v.toLocaleString("en-US", { maximumFractionDigits: 1 });
const CSV = "/datacenter/erw_2026_utility_large_load_filings.csv";
const place = (l: FilingLine) => (l.state ? `${l.company}, ${l.state}` : l.company);

function Figure({ l }: { l: FilingLine }) {
  return (
    <span className="whitespace-nowrap">
      <Num check={`llf|${l.id}|mw`} raw={l.mw}>{whole(l.mw)}</Num>
      {l.unsure ? <span className="text-muted"> (not sure)</span> : null}
      <br />
      <a href={l.url} className="text-xs underline" aria-label={`${l.company}'s filing of ${dayMonth(l.filed)}`}>{dayMonth(l.filed)}</a>
    </span>
  );
}

function Words({ xs }: { xs: FilingLine[] }) {
  return (
    <ul className="list-disc space-y-1 pl-5">
      {xs.map((l) => (
        <li key={l.id}>
          <strong>{l.company}</strong>, {STAGE_HEADS[l.stage].toLowerCase()}: {l.says}{l.caution ? `; ${l.caution}` : ""}.{l.unsure ? ` ${l.unsure}` : ""}
        </li>
      ))}
    </ul>
  );
}

function GridTable({ name, xs }: { name: string; xs: FilingLine[] }) {
  const companies = [...new Set(xs.map((l) => l.company))];
  return (
    <>
      <ToolTable caption={`${name}: megawatts of data centers in the utilities' own filings`} minWidth={560} head={["Utility", ...Object.values(STAGE_HEADS)]}
        rows={companies.map((c) => {
          const own = xs.filter((l) => l.company === c);
          return {
            key: c,
            cells: [place(own[0]), ...(Object.keys(STAGE_HEADS) as (keyof typeof STAGE_HEADS)[]).map((s) => {
              const l = own.find((x) => x.stage === s);
              return l ? <Figure key={s} l={l} /> : <span key={s} className="text-muted">none stated</span>;
            })],
          };
        })} />
      <Fold title={`${name}: what each figure counts`}><Words xs={xs} /></Fold>
    </>
  );
}

export function UtilityFilings() {
  const signed = lines(FILE.one_customer);
  const close = lines(FILE.not_signed);
  const several = lines(FILE.several);
  const source = (
    <>Source: the utilities&apos; own filings with the U.S. Securities and Exchange Commission (EDGAR), {dayMonth(FILE.filed_from)} to {dayMonth(FILE.filed_to)}; each
      figure links its filing. <Link href="/data/methods/utility_large_load_filings">Method</Link>.</>
  );
  return (
    <div data-utility-filings="1">
      <ToolSection title="Where can a gigawatt go?" id="gigawatt" note={source}>
        <p className="mb-3 max-w-3xl text-sm">
          These utilities say they have signed one customer of 1,000 MW or more. A signature is not a connection: few of these are on yet.
        </p>
        <ToolTable caption="One customer of 1,000 MW or more, signed" minWidth={680} words figures={[1]} head={["Utility", "MW signed", "What the filing says", "Its rule for large loads"]}
          rows={signed.map((l) => {
            const rules = rulesOf(l, RULES);
            return {
              key: l.id,
              cells: [
                place(l), <Figure key="f" l={l} />, <span key="w">{l.says}{l.caution ? `; ${l.caution}` : ""}</span>,
                rules.length
                  ? <span key="r">{rules.map((r, i) => <Fragment key={r.id}>{i ? <br /> : null}<a href={r.url} className="underline" title={r.name}>{shortRule(r.name)}</a> ({r.status})</Fragment>)}</span>
                  : <span key="r" className="text-muted">rule not held</span>,
              ],
            };
          })} />
        <ul className="mt-3 max-w-3xl list-disc space-y-1 pl-5 text-sm">
          <li>
            <strong>Asked, not signed:</strong>{" "}
            {close.map((l, i) => <Fragment key={l.id}>{i ? "; " : ""}{place(l)}, <Num check={`llf|${l.id}|mw`} raw={l.mw}>{whole(l.mw)}</Num> MW ({l.says}{l.caution ? `; ${l.caution}` : ""})</Fragment>)}.
          </li>
          <li><strong>Missing:</strong> Google signed with Black Hills in Cheyenne, Wyoming, in September 2026. The filings give the power plants, not the size of the load.</li>
        </ul>
        <Fold title="Signed with several customers, 1,000 MW or more in all">
          <ToolTable caption="Signed with several customers" minWidth={560} words figures={[1]} head={["Utility", "MW signed", "What the filing says"]}
            rows={several.map((l) => ({ key: l.id, cells: [place(l), <Figure key="f" l={l} />, <span key="w">{l.says}{l.caution ? `; ${l.caution}` : ""}{l.unsure ? `. ${l.unsure}` : ""}</span>] }))} />
        </Fold>
      </ToolSection>
      <ToolSection title="What the utilities' own filings say" id="utility-filings" note={source}>
        <p className="mb-3 max-w-3xl text-sm">Do not add these figures: one project can appear in two filings, two stages or two companies. Megawatts of data centers and other large loads, as each utility counts them.</p>
        {FILING_GRIDS.map(([g, name]) => {
          const xs = FILE.lines.filter((l) => l.grid === g);
          return (
            <div key={g} className="mb-6" data-filings-grid={g}>
              <h3 className="mb-2 font-serif text-lg">{name}</h3>
              {xs.length ? <GridTable name={name} xs={xs} /> : <p className="text-sm text-muted">No filing read gives a data-center figure for a utility in this grid.</p>}
            </div>
          );
        })}
        <p className="max-w-3xl text-sm">
          <a href={CSV} className="underline">Every figure in the filings</a> (CSV): {FILE.rows} rows, {FILE.rows_not_sure} of them marked not sure.
          {" "}{FILE.none_named} utility parents whose filings were read state no figure.
        </p>
      </ToolSection>
    </div>
  );
}
