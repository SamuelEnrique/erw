// Energy Research Warehouse (ERW) site, session 135: Thesis Builder (/thesis). The shape of a run and of its report,
// as the database functions of migration 024 hand them over (thesis_list, thesis_get). The report is what a reader of
// /thesis sees: it is written on the server (warehouse/thesis/) and only drawn here. Any list may be empty, and a
// report from a run that stopped early may lack a part: the page reads every field as possibly absent.
import type { PitchbookPayload } from "./pitchbook";
import type { ProviderRow } from "./providers";

export type Text = { text: string; sources: string[] };
export type Missing = { missing: "not_disclosed" | "not_confirmed" | "not_held" | "pitchbook_pending"; note: string };
/** A string is shown as it is. */
export type Cell = string | Missing;
export type Source = { id: string; kind: "web" | "erw"; title: string; url: string; retrieved: string };

export type Trend = {
  n: number; title: string; fact: Text; table: { columns: string[]; rows: Cell[][] };
  chart: { kind: "bar" | "line" | "none"; title: string; category: number; values: number[]; unit: string };
  sources: string[];
  /** Session 169: the real series the chart draws (the table holds its values as published), or null when no series
   * measures the trend, and then `no_series` says so. Absent on every report written before. */
  series?: { id: string; source: string; title: string; unit: string; freq: string; url: string; retrieved: string; points: number; cut: boolean; source_line: string; source_id: string; license?: string } | null;
  no_series?: string;
};
export type LandscapeCompany = {
  name: string; website: string; description: string; founders: Cell; stage: Cell; raised: Cell; location: Cell; signal: string; trends: number[];
  reason: string; sources: string[]; confidence: number; confidence_note: string; sourcing: string[];
  /** Session 158: present when the sentence of `reason` comes from a public page of a data vendor. `mark` is the
   * short words shown beside it ("vendor page") and `note` its hover. Absent on every report written before. */
  reason_vendor?: { mark: string; note: string } | null;
  /** Session 160: present when the sentence of `reason` is from a page's last good text, kept because the page did
   * not give its text when it was asked again. `mark` is the short words shown beside it (the day the text was
   * retrieved), `note` its hover, `retrieved` that day (YYYY-MM-DD). Absent on every report written before. */
  reason_kept?: { mark: string; note: string; retrieved?: string } | null;
  /** Session 160: the company's other names as sources write them, when several names are one company. */
  also?: string[] | null;
};
export type FunnelStage = { id: string; label: string; n: number };
export type FunnelCompany = { name: string; reached: string; stopped: string; score: number | null; sourcing: string[]; sources: string[] };
export type PipelineCompany = { name: string; founders: Cell; signal: string; access: Cell; tam: Cell; trends: number[]; confidence: number; sources: string[] };
export type Round = { date: Cell; company: string; kind: string; amount: Cell; investors: Cell; sources: string[] };
export type Player = {
  name: string; kind: string; ticker: string; metric: string; value: Cell; as_of: string; sources: string[];
  /** Session 14502 (a report written from 6 December 2026): what the company is, "Public", "Private", "Subsidiary",
   * "State-owned", "Government" or "Nonprofit", or "" when no source says. Absent on every report written before; when
   * any player of a report carries it, the Companies tab draws its columns Company, Status, Role in the niche, Latest
   * round, As of. */
  status?: string;
  /** Session 14502: the company's latest announced funding round where a source gives it ("Series C, USD 650 million,
   * February 2026, led by X"), or a Missing; absent or Missing for a listed company. Its sources are the row's. */
  round?: Cell | null;
};
export type Risk = { risk: string; how: string; not_known: string; sources: string[] };
/** Session 14502: one thing that changed in the last twelve months; `date` is "2026-03", "2026-03-14" or "". */
export type Changed = { date: string; text: Text };
/** Session 14502: a question the sources leave open, with the one line that says why it matters. */
export type OpenQuestion = { question: string; why: Text };
export type PolicyAction = { date: string; agency: string; title: string; why: string; url: string; read: string };

export type Report = {
  version: 1 | 2; niche: string; stage: string; geography: string; built: string;      // built: ISO UTC; version 2 since session 169
  sources: Source[];
  scope: { definition: Text; value_chain: { stage: string; what: Text }[]; excluded: { niche: string; why: string }[]; definitions: { term: string; meaning: Text }[];
    /** Session 169 (version 2): what is in scope, and the sub-segments. */
    in_scope?: Text[]; sub_segments?: { name: string; what: Text }[] };
  trends: Trend[];
  landscape: { fact: Text; rule: string; companies: LandscapeCompany[] };
  funnel: { stages: FunnelStage[]; companies: FunnelCompany[] };
  pipeline: { companies: PipelineCompany[] };
  capital: { fact: Text; rounds: Round[] };
  incumbents: { fact: Text; players: Player[] };
  risks: Risk[];
  policy: { fact: string; actions: PolicyAction[] };
  /** Session 169 (version 2): is the market still being installed or already deploying, with the evidence. */
  timing?: { stage: string; text: Text; evidence: Text[];
    /** Session 14502: what changed in the last twelve months, newest first as the report gives it. Absent before. */
    changed?: Changed[] | null } | null;
  /** Session 14502: the open questions, drawn under the risks. Absent on every report written before. */
  open_questions?: OpenQuestion[] | null;
  /** Session 169 (version 2): the columns each connector tab will hold once a provider's answer is pasted. */
  connector_tabs?: { note: string; columns: Record<string, string[]> } | null;
  /** Session 169: present when the run was started with "Run anyway" on a niche the gate refused (lib/thesis/niche.ts;
   * thesis_runs.gate, migration 026, copied here by the runner). Absent on every other report. */
  gate?: { forced?: boolean; why?: string; topic?: string | null; at?: string } | null;
  /** Session 14500: present when the report was written from the research earlier runs of the niche kept
   * (run.py --research-from): those runs, each with its model spend and its searches. Absent on every other report. */
  research_from?: { run_id?: string; usd?: number; searches?: number }[] | null;
  /** Session 14500: the run whose saved research and writing this report was assembled from again, under the checks of
   * the day it was assembled (run.py --assemble-from; no model call). Absent on every other report. */
  assembled_from?: string | null;
};

export type RunStatus = "queued" | "running" | "done" | "failed";
export type PitchbookRequest = {
  format: string; run_id: string; companies: { name: string; website: string; lookups: string[] }[];
  discover: { keywords: string[]; hq: string }; paste_text: string;
};
export type Run = {
  run_id: string; niche: string; stage: string; geography: string; status: RunStatus; note: string;
  requested_at: string; started_at: string | null; finished_at: string | null; report: Report | null;
  pitchbook_request: PitchbookRequest | null; pitchbook_key: string | null; pitchbook: PitchbookPayload | null; pitchbook_received_at: string | null;
  /** Session 150: the rows of the store of provider results (migration 025), read beside the run and attached by the
   * page. Absent on every record of thesis_get: a run that holds none reads as before, its answer PitchBook's. */
  providers?: ProviderRow[] | null;
};
/** A row of thesis_list: a run without its report. */
export type RunRow = {
  run_id: string; niche: string; stage: string; geography: string; status: RunStatus; note: string;
  requested_at: string; started_at: string | null; finished_at: string | null; companies: number; pitchbook: "received" | "pending" | "none";
};
export type { PitchbookPayload, PbCompany, PbAdditional } from "./pitchbook";
