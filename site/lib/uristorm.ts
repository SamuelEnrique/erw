// Energy Research Warehouse (ERW) site, chain 1010 (TEA-04): two sentences on Winter Storm Uri, written from
// site/data/uri_after_shed.json (warehouse/derived/uri_after_shed.py builds it from the merchant snapshot's hourly hub
// prices and Texas's hourly solar output). Nothing is typed here but the words. Pure: no file read, no request.
import raw from "@/data/uri_after_shed.json";

export type UriAfterShed = {
  low_day: string; low_usd_mwh: number; low_hour_local: number;
  hours_after: number; share_after_pct: number; after_from: string; after_to: string;
};

export const URI_AFTER_SHED = raw as unknown as UriAfterShed;

const whole = (v: number) => Math.round(v).toLocaleString("en-US");
const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const dayMonth = (iso: string) => `${Number(iso.slice(8, 10))} ${MONTHS[Number(iso.slice(5, 7)) - 1]}`;

/** Why the price was held at the cap: the lowest hour of the day customers were first cut off. */
export function uriOrderWords(u: UriAfterShed = URI_AFTER_SHED): string {
  return `While customers were being cut off, the price ERCOT's market computed fell as low as ${whole(u.low_usd_mwh)} dollars in one hour of ${dayMonth(u.low_day)}, so the Public Utility Commission of Texas ordered it held at the cap.`;
}

/** The share of a solar plant's storm money that came after the last order to cut load was lifted. */
export function uriAfterShedWords(u: UriAfterShed = URI_AFTER_SHED): string {
  return `${whole(u.share_after_pct)} percent of the storm's money came in the ${u.hours_after} hours after the last order to cut load was lifted.`;
}
