// Energy Research Warehouse (ERW) site, chain 1002 (session 44101): pages of the AI power thesis, each one composed argument. The words and the
// figures are data/thesis/on-site-power-for-ai-datacenters.pages.json; the chart parts are Parts.tsx.
import type A from "@/data/thesis/on-site-power-for-ai-datacenters.pages.json";
import { Opening } from "../Pages";

type P = { w: typeof A };
export function Investors({ w }: P) { return <Opening head={w.investors.head} />; }
export function First({ w }: P) { return <Opening head={w.first.head} />; }
export function Startups({ w }: P) { return <Opening head={w.startups.head} />; }
export function Buyers({ w }: P) { return <Opening head={w.buyers.head} />; }
