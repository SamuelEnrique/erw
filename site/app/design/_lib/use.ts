// Chain 985 (sessions 33020 and 33021): the shapes of data/design985/use.json.
/** code, plain name, the grid's own name, and for each year: the mean MW, the peak MW and the mean MW of each clock hour */
export type Area = [string, string, string, Record<string, [number, number | null, number[]]>];
/** a week: date, stock, and the mean, low and high of the five years before it */
export type Week = [string, number, number, number, number];
export type Tank = { id: string; name: string; unit: string; weeks: Week[]; record: [string, number]; from: string };
export const YEARS = [2019, 2020, 2021, 2022, 2023, 2024, 2025] as const;
/** where a run stands between two years: it holds each year and then slides to the next */
export const slide = (x: number, n: number) => { const i = Math.min(n, Math.floor(x)), f = Math.max(0, (x - i - 0.5) / 0.5), e = f * f * (3 - 2 * f); return { i, next: Math.min(n, i + 1), e, near: Math.min(n, i + (e > 0.5 ? 1 : 0)) }; };
