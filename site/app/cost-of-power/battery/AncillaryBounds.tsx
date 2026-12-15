// Chain 900, session 21011 (part C): the battery's ancillary income between two bounds, the model's (upper) and ERCOT's
// storage fleet's day-ahead awards applied to this battery's MW (lower), over the months both tables hold whole. Drawn
// under the income table in the internal view only, ERCOT only (page.tsx). Figures from lib/battery/asbounds.ts, which
// reads data/battery_as_bounds.json; nothing is requested. Method: docs/methods/battery_stack.md, "Ancillary income
// between two bounds"; replication: /battery/erw_2026_battery_as_bounds_replication.py and .do.
import { Tip, ToolTable } from "@/components/tool/ToolPage";
import type { AsView } from "@/lib/battery/asbounds";

const usd = (v: number) => `USD ${Math.round(v).toLocaleString("en-US")}`;
const monthName = (m: string) => new Date(`${m}-15T12:00:00Z`).toLocaleString("en-US", { month: "long", year: "numeric", timeZone: "UTC" });
const day = (r: string) => (/^\d{8}T/.test(r) ? `${r.slice(0, 4)}-${r.slice(4, 6)}-${r.slice(6, 8)}` : r);

export function AncillaryBounds({ v, gridName }: { v: AsView; gridName: string }) {
  const all = v.rows[v.rows.length - 1];
  const span = `${monthName(v.first)} to ${monthName(v.last)}`;
  return (
    <section className="mt-6" data-as-bounds={`${v.months}`} aria-labelledby="as-bounds-head">
      <h3 id="as-bounds-head" className="font-serif text-lg">
        Ancillary income between two bounds (internal)
        <Tip id="as-bounds" label="the two bounds">
          Upper: this model, which sells each reserve at the hour&apos;s day-ahead clearing price as far as its MW allow, every MW it offers
          cleared (battery_stack_monthly). Lower: what {gridName}&apos;s storage resources were awarded day-ahead for the same services, per MW of
          every storage resource, one with no award included, applied to this battery&apos;s MW (ercot_storage_dam_awards_monthly). Day-ahead
          awards only: no real-time ancillary money. Only the months both tables hold whole are summed; nothing is scaled to a year.
        </Tip>
      </h3>
      <p className="mt-1 max-w-3xl text-sm">
        For {v.mw.toLocaleString("en-US")} MW, {span} ({v.months} months both tables hold whole): ancillary income of{" "}
        <span data-as-upper="ancillary">{usd(all.upper)}</span> at the model&apos;s prices and{" "}
        <span data-as-lower="ancillary">{usd(all.lower)}</span> at what the storage fleet was awarded
        {all.share !== null ? <>, the lower <span data-as-share="ancillary">{all.share.toFixed(1)}</span> percent of the upper</> : null}. With the
        model&apos;s energy income over the same months, {usd(v.energy)}, the income in total is{" "}
        <span data-as-total="upper">{usd(v.totalUpper)}</span> at the upper bound and <span data-as-total="lower">{usd(v.totalLower)}</span> at the lower.
      </p>
      <div className="mt-3">
        <ToolTable caption="Ancillary income between two bounds, by service" minWidth={560}
          head={["Service", "Upper: the model", "Lower: the fleet's awards", "Lower as a share of upper"]}
          rows={v.rows.map((r) => ({
            key: r.key, highlight: r.key === "ancillary",
            cells: [r.name, usd(r.upper), usd(r.lower), r.share === null ? "not held" : `${r.share.toFixed(1)}%`],
          }))} />
      </div>
      {v.cls ? (
        <p className="mt-3 max-w-3xl text-sm" data-as-class={v.cls.months}>
          The same months for the {v.cls.name} alone ({monthName(v.cls.first)} to {monthName(v.cls.last)}, {v.cls.months} whole months in which the
          class holds MW, {v.cls.mwLow.toLocaleString("en-US", { maximumFractionDigits: 1 })} to {v.cls.mwHigh.toLocaleString("en-US", { maximumFractionDigits: 1 })} MW; a
          resource&apos;s hours are its highest state of charge over its highest output seen in real time): applied to this battery&apos;s MW, the class
          was awarded {usd(v.cls.cls)} in ancillary services, the whole fleet {usd(v.cls.fleet)}, and the model takes {usd(v.cls.model)}.
        </p>
      ) : null}
      <p className="mt-2 max-w-3xl text-xs text-muted">
        From battery_stack_monthly (retrieved {day(v.retrieved.model)}) and ercot_storage_dam_awards_monthly (retrieved {day(v.retrieved.awards)}), built{" "}
        {v.built.slice(0, 10)}. Replication: <a href="/battery/erw_2026_battery_as_bounds.csv">data (CSV)</a>,{" "}
        <a href="/battery/erw_2026_battery_as_bounds_replication.py">Python</a>, <a href="/battery/erw_2026_battery_as_bounds_replication.do">Stata do-file</a>.
      </p>
    </section>
  );
}
