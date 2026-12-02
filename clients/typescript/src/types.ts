import type { components } from "./generated/api.js";

// Request bodies come from the contract's openapi.json (`npm run generate`). The workflow
// results response is untyped there, so its shapes are written here from the contract's
// workflow-result.schema.json and the results route's documented OTLP envelope.
export type Schemas = components["schemas"];
export type CheckIn = Schemas["CheckIn"];
export type Delivery = Schemas["Delivery"];
export type ActionOutcome = Schemas["ActionOutcome"];

/**
 * One result of a run for a connection, item shape constellation.item/v2
 * (the contract's workflow-result.schema.json). severity, action.verb, action.mode and
 * action_status are open strings: handle the known values and do not reject a new one.
 */
export interface Result {
  entity: {
    type: string;
    id: string;
    link_id?: string;
    satellite_id?: string;
    ground_station_id?: string;
    antenna_id?: string;
    /** A pass's or link's satellite downlink radio (its network config id) and that radio's band. */
    radio_id?: string;
    band?: string;
    source?: string;
    /** A pass's ground track, when known. */
    track?: Record<string, unknown>[];
    /** On an antenna a linked ground network maps: state, the network's offers, the held booking. */
    booking?: Record<string, unknown>;
    [key: string]: unknown;
  };
  target_at: string;
  until?: string;
  value: { p10?: number | null; p50?: number | null; p90?: number | null; [key: string]: unknown };
  explain?: Record<string, Record<string, unknown>>;
  /** A workflow's item carries workflow_version, a lane's model_release_id; never both. */
  workflow_version?: number;
  model_release_id?: string;
  /** What a lane result's value measures (snr_db, rx_power_dbm) and its unit (dB, dBm). */
  quantity?: string;
  unit?: string;
  series?: { t: string; value: unknown }[];
  /** Known values: info, warning, critical; read any other as info. */
  severity?: "info" | "warning" | "critical" | (string & {});
  /** A sentence for a person: the swap to make, or why there is none. */
  note?: string;
  /**
   * How a priced pass stands against the per-pass contract minimum, when one is set: met (even
   * its p10 reaches it), under (even its p90 falls short) or at_risk (in between).
   */
  minimum?: { gb: number; status: "met" | "under" | "at_risk" | (string & {}) };
  /** Present on advice and approved items; a held item carries only action_status. */
  action?: ResultAction | null;
  /** Known values: pending, approved, rejected. Only approved may be acted on. */
  action_status?: "pending" | "approved" | "rejected" | (string & {}) | null;
  /** The action's own id, the same in every run that carries it. */
  action_id?: string;
  /** The id of the decision on the action, once approved or rejected: act once per decision_id. */
  decision_id?: string;
  [key: string]: unknown;
}

export interface ResultAction {
  /** Known values: reroute, swap. Skip a verb you do not know. */
  verb: "reroute" | "swap" | (string & {});
  /** Known values: suggest, approve. */
  mode: "suggest" | "approve" | (string & {});
  from?: string;
  to?: string | null;
  to_antenna_id?: string | null;
  to_at?: string | null;
  /** A swap is advice. Known values: add (book the backup, keep the original), move (book the backup, release the original); read any other as add. */
  action?: "add" | "move" | (string & {});
  /** Why: adds_capacity, overlap, paid_booking or original_empty. */
  reason?: "adds_capacity" | "overlap" | "paid_booking" | "original_empty" | (string & {});
  /** The backup pass's LOS. */
  to_until?: string;
  /** The backup pass's length in seconds. */
  to_duration_s?: number;
  /** The backup pass's expected GB (p50). */
  to_gb?: number;
  deadline?: string;
  /** The GB the advice adds over doing nothing, at the p50. */
  gain_gb?: number;
  /** @deprecated Use gain_gb. The same gain at the p10. */
  gain_gb_p10?: number;
  /** The ground network's offer for the backup: link, network, slot_id, price, cancel_deadline_utc. */
  to_offer?: Record<string, unknown>;
  /** On a move, the operator's booking of the original to release: link, network, booking_id, price, cancel_deadline_utc, state. */
  from_held?: Record<string, unknown>;
  /** Whether the gain counts toward the run's recovery totals. A backup on the operator's own antennas with no plan on file is advice only. */
  counted?: boolean;
  /** The GB the swap adds to the run's recovery total (0 when not counted). Sum this, never gain_gb. */
  recovered_gb?: number;
  /** Why it is not counted, only when counted is false. */
  counted_reason?: "no_plan_on_file" | "approved" | (string & {});
  [key: string]: unknown;
}

export interface OtlpKeyValue {
  key: string;
  value: Record<string, unknown>;
}

export interface OtlpLogs {
  resource?: { attributes?: OtlpKeyValue[] };
  scopeLogs?: {
    scope?: { name?: string };
    logRecords?: { body: Record<string, unknown>; attributes?: OtlpKeyValue[] }[];
  }[];
}

/** An entry of GET /predictions/feed: one finished run's items as an OTLP log request. */
export interface RawResultsEntry {
  cursor: string;
  otlp: { resourceLogs: OtlpLogs[] };
  next_page?: number;
}

export interface ResultsPage {
  entries: RawResultsEntry[];
  next: string;
  oldest?: string | null;
}

export interface RunInfo {
  workflow: string | undefined;
  workflow_version: number | undefined;
  run_id: string | undefined;
  window_from: string | undefined;
  window_to: string | undefined;
}

/** One feed output of a run for this connection: its items, its settings and the run. */
export interface ResultsPart {
  resource: Record<string, unknown>;
  items: Result[];
  settings: Record<string, unknown>;
  run: RunInfo;
}

/** A run, every page joined, as the parts this reader reads. */
export interface ResultsEntry {
  cursor: string;
  parts: ResultsPart[];
}

/** A custom bridge's manifest (connector.json): the API's ConnectorManifest plus its version. */
export type Manifest = Schemas["ConnectorManifest"] & { version?: string };
