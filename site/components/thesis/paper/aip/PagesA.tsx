// Energy Research Warehouse (ERW) site, chain 1002 (session 44101): pages of the AI power thesis, each one composed argument. The words and the
// figures are data/thesis/on-site-power-for-ai-datacenters.pages.json; the chart parts are Parts.tsx.
import type A from "@/data/thesis/on-site-power-for-ai-datacenters.pages.json";
import { Opening } from "../Pages";

type P = { w: typeof A };
export function Niche({ w }: P) { return <Opening head={w.niche.head} />; }
export function Wait({ w }: P) { return <Opening head={w.wait.head} />; }
export function Sellers({ w }: P) { return <Opening head={w.sellers.head} />; }
export function Late({ w }: P) { return <Opening head={w.late.head} />; }
