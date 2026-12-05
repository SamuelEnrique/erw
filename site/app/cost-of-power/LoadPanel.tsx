"use client";
// Chain 820 (session 12804, the personal laptop): the look A of /cost-of-power, inputs at the left
// (docs/reviews/scv-2026-12-04/look-parts.md). The "Your load" panel drawn with the look parts (components/look): the
// fog panel, a labelled field 44 px tall for each input, the long lists (the ways a flexible load runs, the price years,
// the four summer peaks) in Folds that say their value while closed, one cardinal button. The address and the submit
// are LoadForm.tsx's own, unchanged: the same keys, the price years kept, the scenarios carried. LoadForm.tsx stays on
// disk, undrawn, so that one revert of this file's commit restores the panel.
import type { ReactNode } from "react";
import { useRouter } from "next/navigation";
import { SiteLink as Link } from "@/components/SiteLink";
import { CONTROL, Field, Fold, InputPanel, NumberInput, Select } from "@/components/look";
import { BUYS, DEFAULTS, LIMITS, ORDER, RUNS, hrefOf, type Index, type Inputs, type Run } from "@/lib/datacenter";
import { carry } from "@/lib/datacenter/finance";

const KEYS = ["grid", "region", "mw", "run", "n", "pct", "shift", "buy"] as const;
type Grids = Record<string, { name: string; regions: { id: string; held: string; kind?: string | null; name?: string | null }[] }>;

/** the run's own figure, in the Fold's summary */
function runValue(x: Inputs): string {
  if (x.run === "hours") return `off in ${x.n.toLocaleString("en-US")} hours a year`;
  if (x.run === "share") return `off in ${x.pct} percent of hours`;
  if (x.run === "shift") return `${x.shift} percent of each day moved`;
  return "none, a flat load";
}

export function LoadPanel({ x, grids, extra }: { x: Inputs; grids: Grids; blank?: Index["blank"]; extra?: ReactNode }) {
  const router = useRouter();
  const g = grids[x.grid];
  const zones = g?.regions.filter((r) => r.kind === "zone") ?? [];
  return (
    <InputPanel title="Your load" submit="Show" action="/cost-of-power"
      onSubmit={(e) => {
        e.preventDefault();
        const f = new FormData(e.currentTarget);
        const q = new URLSearchParams();
        for (const k of KEYS) { const v = f.get(k); if (typeof v === "string" && v !== "") q.set(k, v); }
        { const py = new URLSearchParams(window.location.search).get("py"); if (py) q.set("py", py); }
        router.push(`/cost-of-power?${q.toString()}${carry(window.location.search)}`, { scroll: false });
      }}>
      <Field id="dc-grid" label="Grid">
        <Select id="dc-grid" name="grid" defaultValue={x.grid} data-load-grid="1"
          options={ORDER.filter((id) => grids[id]).map((id) => ({ value: id, label: grids[id].name }))}
          onChange={(e) => router.push(`${hrefOf(x, { grid: e.target.value, region: "" })}${carry(window.location.search)}`, { scroll: false })} />
      </Field>
      <Field id="dc-region" label="Region">
        <select id="dc-region" name="region" defaultValue={x.region} className={CONTROL} data-region="1">
          {zones.length ? (
            <>
              <optgroup label="Load zones">{zones.map((r) => <option key={r.id} value={r.id} title={r.name ?? undefined}>{r.id} ({r.held})</option>)}</optgroup>
              <optgroup label="Trading hubs">{g!.regions.filter((r) => r.kind !== "zone").map((r) => <option key={r.id} value={r.id}>{r.id} ({r.held})</option>)}</optgroup>
            </>
          ) : g?.regions.map((r) => <option key={r.id} value={r.id}>{r.id} ({r.held})</option>)}
        </select>
      </Field>
      <Field id="dc-mw" label="Size, MW">
        <NumberInput id="dc-mw" name="mw" min={LIMITS.mw[0]} max={LIMITS.mw[1]} step="any" autoComplete="off" defaultValue={x.mw} />
      </Field>
      <Field id="dc-run" label="How it runs">
        <Select id="dc-run" name="run" defaultValue={x.run} options={(Object.keys(RUNS) as Run[]).map((r) => ({ value: r, label: RUNS[r] }))} />
      </Field>
      <Fold label="Flexibility" value={runValue(x)} open={x.run !== "flat"}>
        <div className="flex flex-col gap-3">
          <Field id="dc-n" label="Hours a year off"><NumberInput id="dc-n" name="n" min={0} max={8784} step={1} autoComplete="off" defaultValue={x.n} /></Field>
          <Field id="dc-pct" label="Percent of hours off"><NumberInput id="dc-pct" name="pct" min={0} max={100} step="any" autoComplete="off" defaultValue={x.pct} /></Field>
          <Field id="dc-shift" label="Percent of a day's energy moved"><NumberInput id="dc-shift" name="shift" min={0} max={50} step="any" autoComplete="off" defaultValue={x.shift} /></Field>
        </div>
      </Fold>
      <Field id="dc-buy" label="How it buys">
        <Select id="dc-buy" name="buy" defaultValue={x.buy} options={(Object.keys(BUYS) as (keyof typeof BUYS)[]).map((b) => ({ value: b, label: BUYS[b] }))} />
      </Field>
      {extra}
      <Link href={hrefOf(x, { mw: DEFAULTS.mw, run: "flat", buy: "rt", gpu: DEFAULTS.gpu, pue: DEFAULTS.pue })} scroll={false} className="text-sm" data-load-reset="1">Reset your load</Link>
    </InputPanel>
  );
}
