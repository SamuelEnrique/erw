// Energy Research Warehouse (ERW) site, chain 1010, item TEA-23: the tour's stops as its three files draw them (the
// first page, a stop's page and the progress bar). The release list decides which pages are open (lib/openpages.ts,
// `named`: every page until the site opens, then the live ones), the pause switch of the newsletters and the newest
// Digest held decide the Digest's words. The plain function is ./shown.ts.
import { digestDates } from "@/lib/markdown";
import { named } from "@/lib/openpages";
import { NEWSLETTERS_PAUSED } from "@/lib/pages";
import { STOPS, type Stop } from "@/lib/tour";
import { shownOf } from "./shown";

/** The stops a visitor is shown, in the path's order; a stop's number on the tour is its place in this list. */
export const shownStops = (): Stop[] => shownOf(STOPS, named, NEWSLETTERS_PAUSED, digestDates()[0]);
