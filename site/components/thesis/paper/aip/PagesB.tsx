// Energy Research Warehouse (ERW) site, chain 1002 (session 44101): pages of the AI power thesis, each one composed argument. The words and the
// figures are data/thesis/on-site-power-for-ai-datacenters.pages.json; the chart parts are Parts.tsx.
import type A from "@/data/thesis/on-site-power-for-ai-datacenters.pages.json";
import { Opening } from "../Pages";

type P = { w: typeof A };
export function TheMap({ w }: P) { return <Opening head={w.map.head} />; }
export function Promises({ w }: P) { return <Opening head={w.trends.head} />; }
export function Cost({ w }: P) { return <Opening head={w.cost.head} />; }
export function Return({ w }: P) { return <Opening head={w.return.head} />; }
