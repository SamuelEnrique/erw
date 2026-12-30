// Chain 985 (session 33015): the shapes of data/design985/play.json, and the rules both battery directions play by (the game's own Easy).
import { DEFAULT_SETTINGS, rulesOf, type Action } from "@/lib/battery";
import { DEFAULTS, type Inputs } from "@/lib/ev";

export type Day = { slug: string; date: string; title: string; grid: string; price: number[]; perfect: { actions: Action[]; score: number }; eight: { plan: Action[]; score: number } };
/** code, name, home power in USD/MWh, gasoline in USD/gal, whose gasoline price it is */
export type EvState = [string, string, number | null, number | null, string | null];
export type Ev = { us: EvState; states: EvState[]; power_month: string; gas_week: string };
export const RULES = rulesOf(DEFAULT_SETTINGS, "easy");
export const usd = (v: number, d = 2) => `${v < 0 ? "-" : ""}$${Math.abs(v).toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d })}`;
export const placeOf = (d: Day) => (d.grid === "CAISO" ? "Southern California" : "Texas");
export const inputs = (s: EvState, over: Partial<Inputs> = {}): Inputs | null => (s[2] == null || s[3] == null ? null : { miles: DEFAULTS.miles.value, mpg: DEFAULTS.mpg.value, kwhPerMile: DEFAULTS.kwhPerMile.value, gasCar: DEFAULTS.gasCar.value, evCar: DEFAULTS.evCar.value, years: DEFAULTS.years.value, rate: DEFAULTS.rate.value, credit: 0, gasUsdPerGal: s[3], powerUsdPerMwh: s[2], ...over });
