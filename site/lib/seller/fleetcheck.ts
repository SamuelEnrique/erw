// Energy Research Warehouse (ERW) site, chain 1010, item GEN-01. The generator tab takes a solar plant's energy from
// the whole fleet: the grid's hourly solar output over the nameplate EIA lists as operating that month. In Texas the
// output counts plants that EIA does not yet list as operating, and the megawatts do not, so the energy per MW is too
// high. Until the model's shape is built again from the plants' own output, the page says so under its income table.
//
//   EIA's figure: the plants EIA-860M lists as operating from before the twelve months to after them and that report
//     in every one of the months (EIA-923), their own net generation over their own nameplate.
//   the page's figure: the model's energy per MW over the same twelve months.
//
// Both sides are worked out here, EIA's from data/seller_fleet_check.json (written by
// warehouse/derived/seller_fleet_check.py from the two EIA tables: no new read of the live set) and the page's from
// the months the page already holds. No figure of the sentence is typed. Nothing is drawn where the file holds no
// twelve months the page holds too, or where the page's figure stands less than 5 percent above EIA's: the sentence
// goes by itself when the shape is mended.
import data from "@/data/seller_fleet_check.json";

export type FleetWindow = { from: string; to: string; plants: number; mw: number; mwh: number };
export type FleetYear = { year: string; fleet_mwh: number; before_listing_mwh: number; before_listing_plants: number };
export type FleetCheckFile = { cases: Record<string, Record<string, { ba: string; fuel: string; windows: FleetWindow[]; years: FleetYear[] }>> };
export const FLEET_CHECK = data as unknown as FleetCheckFile;

/** The page says nothing while its figure is within this share of EIA's. */
export const FLEET_CHECK_FLOOR = 0.05;

export type FleetCheck = {
  /** the twelve months compared, YYYY-MM, and whether they are the page's own last twelve */
  from: string; to: string; same: boolean;
  plants: number;
  /** MWh per MW over the twelve months: EIA's plants, and the page's fleet */
  eia: number; page: number;
  /** the page's figure over EIA's, less one */
  over: number;
  /** "about a fifth", "about a quarter", or the percent in words */
  howMuch: string;
};

const monthsOf = (from: string, to: string): string[] => {
  const out: string[] = [];
  let y = Number(from.slice(0, 4)), m = Number(from.slice(5, 7));
  for (let k = 0; k < 240; k++) {
    const id = `${y}-${String(m).padStart(2, "0")}`;
    out.push(id);
    if (id === to) return out;
    m += 1;
    if (m > 12) { m = 1; y += 1; }
  }
  return [];
};

/** How far above, in the words a reader uses: a fifth from 17.5 to 22.5 percent, a quarter to 27.5, else the percent. */
export function howMuchWords(over: number): string {
  const pct = over * 100;
  if (pct >= 17.5 && pct < 22.5) return "about a fifth";
  if (pct >= 22.5 && pct < 27.5) return "about a quarter";
  return `about ${Math.round(pct)} percent`;
}

/** EIA's figure rounded as the sentence gives it: to the nearest ten MWh per MW. */
export const aboutTen = (v: number): number => Math.round(v / 10) * 10;

/**
 * The comparison for a grid and an asset. `months` are the page's own (energy in MWh for `mw` megawatts); `twelve` is
 * the page's last twelve months, first and last. The file's run for those very months is used when it holds one; else
 * its newest run whose every month the page holds. Null when there is none, or when the page is not at least
 * FLEET_CHECK_FLOOR above EIA.
 */
export function fleetCheck(
  grid: string, asset: string, months: { m: string; held: boolean; energy: number }[], mw: number,
  twelve: { from: string; to: string } | null, file: FleetCheckFile = FLEET_CHECK,
): FleetCheck | null {
  const windows = file.cases[grid]?.[asset]?.windows;
  if (!windows || !windows.length || !(mw > 0)) return null;
  const by = new Map(months.filter((r) => r.held).map((r) => [r.m, r.energy / mw]));
  const whole = (w: FleetWindow) => { const ms = monthsOf(w.from, w.to); return ms.length === 12 && ms.every((m) => by.has(m)) && w.mw > 0; };
  const own = twelve ? windows.find((w) => w.from === twelve.from && w.to === twelve.to && whole(w)) : undefined;
  const w = own ?? [...windows].reverse().find(whole);
  if (!w) return null;
  const page = monthsOf(w.from, w.to).reduce((a, m) => a + by.get(m)!, 0);
  const eia = w.mwh / w.mw;
  const over = page / eia - 1;
  if (!(over >= FLEET_CHECK_FLOOR)) return null;
  return { from: w.from, to: w.to, same: Boolean(own), plants: w.plants, eia, page, over, howMuch: howMuchWords(over) };
}

/** What the cause rests on, for the newest whole year the file holds: the share of the fleet's output in EIA's plant
 *  reports that was made by plants in months before EIA lists them as operating. Null when the file holds no year. */
export function beforeListing(grid: string, asset: string, file: FleetCheckFile = FLEET_CHECK): { year: string; share: number; plants: number } | null {
  const y = file.cases[grid]?.[asset]?.years.at(-1);
  return y && y.fleet_mwh > 0 ? { year: y.year, share: y.before_listing_mwh / y.fleet_mwh, plants: y.before_listing_plants } : null;
}
