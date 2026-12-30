// Chain 985 (sessions 33006, 33007): what the Batteries and Generators directions read from data/design985/earn.json.
export type BatCase = { months: [string, number, number][]; capex: number; fom: number; debt: number };                 // month, energy, ancillary: USD per kW
export type GenCase = { months: [string, number, number, number][]; capex: number; fom: number; debt: number; at: string };  // month, USD, MWh for 100 MW, the flat price
export const MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
export const ym = (s: string) => `${MON[Number(s.slice(5, 7)) - 1]} ${s.slice(0, 4)}`;
export const usd2 = (v: number) => v.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
export const whole = (v: number) => Math.round(v).toLocaleString("en-US");
/** USD per kW on 100 MW, in words: 888 is USD 88.80 million */
export const on100 = (perKw: number) => (Math.abs(perKw) >= 10000 ? `${usd2(Math.abs(perKw) / 10000)} billion` : `${usd2(Math.abs(perKw) / 10)} million`);
export const sum = (xs: number[]) => xs.reduce((s, x) => s + x, 0);
