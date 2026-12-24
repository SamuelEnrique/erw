// Energy Research Warehouse (ERW) site, session 30052: the names of the queue owners on /queues/places. The table keeps Lawrence Berkeley
// National Laboratory's code for each (lbnl_entity: "TSGT", "CLPT"), and a reader cannot tell who that is. The names are
// the laboratory's own, from the sheet "01. Balancing Areas" of the same workbook (Queued Up, 2026 edition, through 2025);
// the workbook gives no key from code to name, so the pairing is the ERW's, by the letters. The laboratory lists "Salt
// River Projects (5 entities)" and "WAPA (5 entities)" without naming the five, so those keep the code beside the name.
// A code not listed here is drawn as it is. Pure, no import.
export const QUEUE_OWNER: Record<string, string> = {
  AEC: "Associated Electric Coop.", APS: "Arizona Public Service", Avista: "Avista", BHCT: "Black Hills Colorado", BHP: "Black Hills",
  BPA: "Bonneville Power Admin.", CLPT: "Cheyenne Light Fuel & Power", CPUD: "Chelan PUD", CSU: "Colorado Springs Utilities",
  Dominion: "Dominion", Duke: "Duke (Carolinas, Florida, Progress)", EPE: "El Paso Electric", FPL: "Florida Power & Light",
  GTC: "Georgia Transmission Corp.", GrantPUD: "Grant PUD", IID: "Imperial Irrigation District", IP: "Idaho Power",
  JEA: "Jacksonville Electric Authority", LADWP: "L.A. Dept. Water & Power", "LGE-KU": "LG&E & KU Energy", "N-C": "Navajo-Crystal",
  NVE: "NV Energy", NWMT: "NorthWestern", OUC: "Orlando Utilities Commission", PGE: "Portland General Electric",
  PNM: "Public Service Co. of NM", PRPA: "Platte River Power Authority", PSCo: "Public Service Co. of CO", PSE: "Puget Sound Energy",
  PacifiCorp: "PacifiCorp", "S-C": "Santee Cooper", SEC: "Seminole Electric Coop.", SMUD: "Sacramento Municipal Utility District",
  SOCO: "Southern Company", SRP: "Salt River Project", SRP_ANPP: "Salt River Project (ANPP)", SRP_Gila: "Salt River Project (Gila)",
  "SRP_PV-PC": "Salt River Project (PV-PC)", SRP_SWV: "Salt River Project (SWV)", TEC: "Tampa Electric Co.", TEP: "Tucson Electric Power",
  TPU: "Tacoma Public Utilities", TSGT: "Tri-State G&T", TVA: "Tennessee Valley Authority", "WAPA-DSW": "WAPA (DSW)",
  "WAPA-IS": "WAPA (IS)", "WAPA-MPP": "WAPA (MPP)", "WAPA-RM": "WAPA (RM)", "WAPA-SN": "WAPA (SN)",
};
export const ownerName = (code: string) => QUEUE_OWNER[code] ?? code;
