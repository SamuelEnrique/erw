import { EIA_METHOD_URL, caisoDemandRateWords } from "@/lib/caisodemandrate";

// Chain 1010 (LIB-15): one sentence beside California's CO2 rate of demand, wherever the Grid tool prints it: what the
// ERW divides by, what EIA divides by, and by how much EIA's own rate stands apart in the newest year. The words and
// their figures are lib/caisodemandrate.ts (read from data/caiso_demand_rate.json); the hover says over which hours.
export function CaisoDemandRate({ className = "mt-2" }: { className?: string }) {
  const w = caisoDemandRateWords();
  return (
    <p className={`${className} max-w-3xl text-sm`} data-caiso-demand-rate={w.year}>
      <span title={w.why} className="cursor-help">{w.words}</span>{" "}
      <a href={EIA_METHOD_URL} rel="noreferrer" className="underline">EIA&apos;s account of its data</a>.
    </p>
  );
}
