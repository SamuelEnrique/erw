// Energy Research Warehouse (ERW) site, chain 1002 (session 44101): pages of the AI power thesis, each one composed argument. The words and the
// figures are data/thesis/on-site-power-for-ai-datacenters.pages.json; the chart parts are Parts.tsx.
import type A from "@/data/thesis/on-site-power-for-ai-datacenters.pages.json";
import { Opening } from "../Pages";

type P = { w: typeof A };
export function Compare({ w }: P) { return <Opening head={w.compare.head} />; }
export function Exit({ w }: P) { return <Opening head={w.exit.head} />; }
export function Rules({ w }: P) { return <Opening head={w.rules.head} />; }
export function Capital({ w }: P) { return <Opening head={w.capital.head} />; }
