// Energy Research Warehouse (ERW) site, session 30026.
/** Where each grid publishes its queue: report_url of warehouse/metadata/sources.csv (a test holds the two equal). */
export const QUEUE_ADDRESS: Record<string, string> = {
  ercot: "https://www.ercot.com/mp/data-products/data-product-details?id=PG7-200-ER",
  caiso: "http://www.caiso.com/PublishedDocuments/PublicQueueReport.xlsx",
  spp: "https://opsportal.spp.org/Studies/GIActive",
  isone: "https://irtt.iso-ne.com/reports/external",
};
