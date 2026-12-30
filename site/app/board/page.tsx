import type { Metadata } from "next";
import { BoardView } from "@/components/board/BoardView";
import { Brand } from "@/components/Brand";
import { SiteLink } from "@/components/SiteLink";
import { AskForm } from "@/app/ask/AskForm";
import boardQuestions from "@/data/board_questions.json";
import { TableDownloads } from "@/components/tool/TableDownloads";
import { Fold } from "@/components/look";  // session 30037 (row C990-8): the license lines in one fold, as on /grid
import { TableLicenses } from "@/components/tool/TableLicenses";
import { DecisionsBlock } from "@/components/tool/DecisionsBlock";
import { BOARD_DECISIONS } from "@/lib/decisions";
import fileJson from "@/data/board.json";
import { holdRows, type BoardFile } from "@/lib/board";
import { withEquities } from "@/lib/equities";
import { equitiesBoard } from "@/lib/equitiesfiles";
import { gridName, licenseHeldGrids } from "@/lib/license";
import { untilLive } from "@/lib/release";  // session 30064: the keep-away tag ends when this page opens

// Session 132: the price board and its markets workbench, one page at one address. It holds what the first board,
// version 3, the version 4 work and /markets showed (those addresses now redirect here: next.config.ts; their pages
// are kept, unrouted, under app/_retired), with ERCOT's history since 2015 as a link to its explorer, and the series
// the session added. Every figure is in the site's own file (data/board.json, written by
// warehouse/derived/board_page.py from tables already in the warehouse); the workbench reads one small file a series
// when a row is opened (public/board/). Method, sources and gaps: docs/methods/price_board.md.
// Session 240: on the brand (components/Brand.tsx, app/tokens.css). A top block of the twelve numbers a trader checks first
// (lib/board.ts, TOP_TWELVE: the one list), then the wall as it was, folded by group, with the workbench beside it.
export const metadata: Metadata = untilLive("/board", { title: "Price board", robots: { index: false, follow: false } });

// session 1116: the rows of the grids held for a license on the day are made "license needed" here, on the server, so no
// held figure is in what the browser receives (lib/board.ts, holdRows)
// session 10402 (chain 720, part D): with the energy equities group after the board's own groups (lib/equities.ts
// withEquities: the rows of site/data/equities/board.json in the board's own row form; nothing of the board moves, and
// with no equities file the board's file is handed back as it is)
const raw = withEquities(fileJson as unknown as BoardFile, equitiesBoard());

// Session 328: the tables board_page.py reads (scripts/page_tables.py on this page and its builder); the downloads keep
// those in the public catalogue, each as its CSV with a Python and a Stata reader
const TABLES = ["ercot_all_hub_prices_history", "iso_hub_prices_history", "caiso_as_prices", "ercot_as_prices", "nyiso_as_prices", "spp_as_prices",
  "eia_fuel_spot_prices", "eia_product_spot_prices", "eia_crude_stream_prices", "eia_power_plant_fuel_costs", "eia_regional_retail_fuel_prices",
  "eia_retail_electricity_prices", "carb_lcfs_credit_prices", "frb_treasury_yields", "imf_commodity_prices",
  // session 1117: three public price tables the board did not draw
  "wb_commodity_prices_monthly", "eia_gas_prices_state_monthly", "eia_heating_fuel_prices_weekly",
  // session 2503: CARB's auction settlement prices, drawn since session 1135, named on the license line and the downloads too
  "carb_auction_allowance_prices",
  // sessions 1601 to 1604 (chain 165): the tables of the rows they added
  "ercot_zone_prices_history", "iso_zone_prices_history", "node_basis_summary", "ercot_rtm_price_adders", "eia_gas_storage_weekly",
  "eia_lng_exports_monthly", "eia_gas_trade_monthly", "eia_crude_first_purchase_prices", "eia_retail_fuel_prices", "ercot_4cp_intervals",
  // session 3751: the 4CP rows' real-time hub price (session 1626) and the fleet's stated heat rates (session 1606), read by board_page.py
  "iso_rtm_hub_prices", "eia_heat_rates_annual"];

// session 1145: the five board questions of warehouse/chat/eval/questions_s1122.yaml, as examples a reader can click
const BOARD_QUESTIONS = (boardQuestions as { questions: { question: string }[] }).questions.map((q) => q.question);

export default function Board() {
  const file = holdRows(raw, licenseHeldGrids().map(gridName));
  // session 502: the same list, with each table's license, under the title
  // session 1137: the rows drawn here, as one CSV (app/board/rows/route.ts), beside each table's own download
  return <Brand><BoardView file={file} under={<Fold label="Tables and licenses" value={`${new Set(TABLES).size} tables`}><TableLicenses tables={TABLES} /></Fold>} footer={<><p className="mb-2 text-sm" data-board-rows="1"><SiteLink href="/board/rows">The rows drawn here, as one CSV</SiteLink> (every figure of this page, each with its source; a held row with none), with a reader in <SiteLink href="/board/rows/python">Python</SiteLink> and in <SiteLink href="/board/rows/stata">Stata</SiteLink></p><section className="mb-6" aria-label="Ask the board" data-board-ask="1"><h2 className="mb-1 text-lg">Ask the board</h2><p className="mb-2 max-w-3xl text-sm">Questions of the board's own derived tables, answered by the general chat: every number from a query, each hub's value with its own date.</p><AskForm examples={BOARD_QUESTIONS} placeholder="For example: which hub is highest today?" /></section><DecisionsBlock id="7018" title="Decisions on this page (each with its default and its source on hover)" items={BOARD_DECISIONS} /><TableDownloads tables={TABLES} /></>} /></Brand>;
}
