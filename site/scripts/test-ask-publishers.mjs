// Energy Research Warehouse (ERW) site, chain 805 (session 12410): window 3's hostile read A5. The source cell of an
// answer names the publishers of the rows read, never every grid of a consolidated table.
//   node --import ./scripts/alias-register.mjs scripts/test-ask-publishers.mjs
import { entityPrefix, publishersRead } from "../lib/chat/publishers.ts";

let failed = 0;
const eq = (got, want, what) => { if (JSON.stringify(got) !== JSON.stringify(want)) { failed++; console.error("FAIL:", what, JSON.stringify(got)); } };

const HUBS = "caiso:PRC_INTVL_LMP;ercot:NP6-905-CD;miso:rt_lmp_final;spp:rtbm_lmp_by_settlement_location";
eq(publishersRead(HUBS, ["ercot:HB_HOUSTON"]), ["ERCOT"], "an ERCOT read names ERCOT only");
eq(publishersRead(HUBS, ["ercot:HB_HOUSTON", "caiso:TH_SP15_GEN-APND"]), ["CAISO", "ERCOT"], "two grids read, both named, in the report's order");
eq(publishersRead(HUBS, []), ["CAISO", "ERCOT", "MISO", "SPP"], "no entity read: every publisher the table holds");
eq(publishersRead("eia930:EIA-930;erw:carbon_intensity", ["eia930:SWPP"]), ["EIA"], "an EIA-930 read");
eq(publishersRead("caiso:curtailment;spp:curtailment", ["iso:spp"]), ["SPP"], "an iso:<grid> entity reads as its grid");
eq(publishersRead("abc:x", ["ercot:HB_HOUSTON"]), ["ABC"], "an unknown publisher by its prefix");
eq(publishersRead("", ["ercot:HB_HOUSTON"]), [], "no source report: nothing named");
eq(entityPrefix("iso:caiso"), "caiso", "iso:<grid>");
eq(entityPrefix("HB_HOUSTON"), null, "no prefix");

if (failed) { console.error(`${failed} failed`); process.exit(1); }
console.log("ok: the source cell names the publishers of the rows read");
