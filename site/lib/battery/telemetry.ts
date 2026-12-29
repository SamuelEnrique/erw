// Energy Research Warehouse (ERW) site, chain 1010, items BAT-11 and BAT-13: two figures of ERCOT's real storage fleet
// that the battery tab sets beside what its model assumes. Both come from data/battery_fleet_telemetry.json, worked out
// from ERCOT's telemetry by resource and hour (ercot_sced_esr_hourly; 60-Day SCED Disclosure Reports) by
// warehouse/derived/battery_fleet_telemetry.py: no figure is typed here or on the page, and the page makes no new read.
//
//   fleetReturned      the energy the fleet put out over the energy it took in, over every resource-hour held, as a
//                      whole percent, with the months the table holds
//   regulationCalled   how far a resource's output moved off its base point for each MWh of regulation held, in hours
//                      holding regulation and no other reserve: the mean of the Reg Up and Reg Down shares, as a whole
//                      percent
//
// Either is null when the file lacks what it needs: the page then says only what the model does.
import file from "@/data/battery_fleet_telemetry.json";

export type FleetTelemetry = {
  table: string; source: string | null; first_day: string; last_day: string; operating_days: number;
  resources: number; resource_hours: number; discharge_mwh: number; charge_mwh: number; round_trip: number;
  regulation: { resource_hours: number; up: number; down: number; rule: string } | null;
};
export const FLEET_TELEMETRY = file as unknown as FleetTelemetry;

const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const ok = (v: unknown): v is number => typeof v === "number" && Number.isFinite(v);

/** "February to August 2026", or "November 2025 to March 2026", from the first and last operating days held. */
export function monthsHeld(t: FleetTelemetry = FLEET_TELEMETRY): string | null {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(t?.first_day ?? "") || !/^\d{4}-\d{2}-\d{2}$/.test(t?.last_day ?? "")) return null;
  const y0 = t.first_day.slice(0, 4), y1 = t.last_day.slice(0, 4);
  const m0 = MONTHS[Number(t.first_day.slice(5, 7)) - 1], m1 = MONTHS[Number(t.last_day.slice(5, 7)) - 1];
  if (!m0 || !m1) return null;
  if (y0 === y1 && m0 === m1) return `${m0} ${y0}`;
  return y0 === y1 ? `${m0} to ${m1} ${y1}` : `${m0} ${y0} to ${m1} ${y1}`;
}

export function fleetReturned(t: FleetTelemetry = FLEET_TELEMETRY): { pct: number; raw: number; months: string } | null {
  const months = monthsHeld(t);
  if (!months || !ok(t.discharge_mwh) || !ok(t.charge_mwh) || t.charge_mwh <= 0) return null;
  const raw = t.discharge_mwh / t.charge_mwh;
  return { pct: Math.round(100 * raw), raw, months };
}

export function regulationCalled(t: FleetTelemetry = FLEET_TELEMETRY): { pct: number; up: number; down: number; hours: number; months: string } | null {
  const months = monthsHeld(t), r = t?.regulation;
  if (!months || !r || !ok(r.up) || !ok(r.down) || !(r.resource_hours > 0)) return null;
  return { pct: Math.round((100 * (r.up + r.down)) / 2), up: r.up, down: r.down, hours: r.resource_hours, months };
}
