export type EnvZone = "draught" | "warm";
export type WallSide = "north" | "south" | "west" | "east";
export type OpeningKind = "window" | "entrance";
export type RsvpStatus = "confirmed" | "pending" | "declined";
export type PreferenceStrength = "none" | "normal" | "strong";
export type PlanStatus = "unplanned" | "draft" | "approved";

export interface Opening {
  opening_id: string;
  label: string;
  kind: OpeningKind;
  wall: WallSide;
  offset: number;
  length: number;
}

export interface HeatSource {
  heater_id: string;
  label: string;
  x: number;
  y: number;
  power: number;
}

export interface ThermalField {
  nx: number;
  ny: number;
  min_temp_c: number;
  max_temp_c: number;
  grid: number[][];
}

export interface EnvThresholds {
  draught_distance: number;
  exterior_temp_c: number;
  indoor_target_c: number;
  draught_temp_c: number;
}

export interface TableConfig {
  table_id: string;
  table_number: number;
  name?: string | null;
  x: number;
  y: number;
  capacity: number;
  accessible_seats: number;
  env_override?: EnvZone | null;
}

export interface ClassifiedTable extends TableConfig {
  auto_env: EnvZone;
  effective_env: EnvZone;
  temperature_c: number;
  effective_temp_c: number;
  thermal_comfort: number;
  nearest_opening_distance?: number | null;
  nearest_opening_id?: string | null;
  nearest_opening_label?: string | null;
}

export interface VenueConfig {
  width: number;
  height: number;
  table_radius: number;
  mandap_wall: WallSide;
  thresholds: EnvThresholds;
  openings: Opening[];
  heaters?: HeatSource[];
  tables: TableConfig[];
}

export interface Guest {
  guest_id: string;
  name: string;
  email?: string | null;
  group?: string | null;
  group_priority: PreferenceStrength;
  rsvp_status: RsvpStatus;
  wheelchair_required: boolean;
  draught_free_required: boolean;
  must_not_sit_with: string[];
  role_note?: string | null;
  auth_token?: string | null;
}

export interface SolverWeights {
  group_weight: number;
  warmth_weight: number;
  stability_weight: number;
  singleton_weight: number;
  time_limit_seconds: number;
}

export interface ConstraintViolation {
  code: string;
  severity: "hard" | "soft";
  message: string;
  guest_ids: string[];
  table_ids: string[];
}

export interface SoftPreferenceDetail {
  category: "group" | "warmth" | "stability";
  subject: string;
  strength: PreferenceStrength;
  satisfied: boolean;
  satisfaction_ratio: number;
  detail: string;
}

export interface TableSummary {
  table_id: string;
  table_number: number;
  capacity: number;
  occupancy: number;
  seats_used: number;
  wheelchair_count: number;
  unoccupied_seats: number;
  accessible_seats: number;
  accessible_used: number;
  effective_env: EnvZone;
  guest_ids: string[];
}

export interface PreferenceMetrics {
  overall_satisfaction_pct: number;
  formula_explanation: string;
  earned_weight: number;
  total_possible_weight: number;
  tier2_thermal_pct?: number;
  tier3_social_pct?: number;
  groups_total: number;
  groups_intact: number;
  warmth_requests_total: number;
  warmth_requests_satisfied: number;
  stability_applicable: number;
  stability_preserved: number;
}

export interface SeatingPlan {
  plan_id: string;
  status: "draft" | "approved";
  created_at: string;
  updated_at: string;
  solve_status: "OPTIMAL" | "FEASIBLE" | "INFEASIBLE" | "MANUAL";
  solve_time_ms: number;
  assignments: Record<string, string>;
  table_summaries: TableSummary[];
  total_confirmed_guests: number;
  total_capacity: number;
  unoccupied_seats_total: number;
  hard_valid: boolean;
  hard_violations: ConstraintViolation[];
  satisfied_preferences: SoftPreferenceDetail[];
  unsatisfied_preferences: SoftPreferenceDetail[];
  metrics: PreferenceMetrics;
  infeasibility_reasons: string[];
  weights_used: SolverWeights;
}

export interface GuestMoveDiff {
  guest_id: string;
  guest_name: string;
  group?: string | null;
  from_table_id?: string | null;
  from_table_number?: number | null;
  to_table_id?: string | null;
  to_table_number?: number | null;
  change_type: "added" | "moved" | "removed" | "unchanged";
}

export interface ProposalDiff {
  previous_plan_id?: string | null;
  proposed_plan: SeatingPlan;
  added_count: number;
  moved_count: number;
  removed_count: number;
  unchanged_count: number;
  diffs: GuestMoveDiff[];
}

export interface WeddingState {
  wedding_id: string;
  wedding_name: string;
  couple_names: string;
  event_date: string;
  is_demo: boolean;
  updated_at: string;
  version?: number;
  owner_sub?: string | null;
  venue: VenueConfig;
  classified_tables: ClassifiedTable[];
  thermal_field?: ThermalField | null;
  guests: Guest[];
  approved_plan?: SeatingPlan | null;
  draft_proposal?: ProposalDiff | null;
  solver_weights: SolverWeights;
}

export interface AuthConfig {
  cognito_enabled: boolean;
  region: string;
  user_pool_id?: string | null;
  app_client_id?: string | null;
  cognito_domain?: string | null;
  email_test_mode: boolean;
  test_recipient_email?: string | null;
}

export interface StateHistorySummary {
  version: number;
  parent_version?: number | null;
  action: string;
  actor: string;
  summary: string;
  changed_keys: string[];
  reverted_version?: number | null;
  created_at: string;
}

export interface StateDeltaEvent {
  version: number;
  parent_version?: number | null;
  action: string;
  actor: string;
  summary: string;
  forward_patch: Record<string, unknown>;
  inverse_patch: Record<string, unknown>;
  reverted_version?: number | null;
  created_at: string;
}

export type InviteStatus = "not_sent" | "queued" | "sent" | "bounced" | "revoked";

export interface GuestPassRecord {
  guest_id: string;
  wedding_id: string;
  pass_version: number;
  jti: string;
  invite_status: InviteStatus;
  last_sent_at?: string | null;
  last_sent_to?: string | null;
  checked_in_at?: string | null;
}

export interface GuestQrPreview {
  guest_id: string;
  guest_name: string;
  group?: string | null;
  rsvp_status: RsvpStatus;
  auth_token?: string | null;
  token: string;
  qr_data_url: string;
  pass_record: GuestPassRecord;
}

export interface QrVerifyResponse {
  authorized: boolean;
  reason: string;
  wedding_id?: string | null;
  guest_id?: string | null;
  guest_name?: string | null;
  group?: string | null;
  previous_rsvp_status?: RsvpStatus | null;
  rsvp_status?: RsvpStatus | null;
  auto_seated?: boolean;
  checked_in_at?: string | null;
}

export interface PublicRsvpInfoResponse {
  valid: boolean;
  reason: string;
  wedding_name?: string | null;
  couple_names?: string | null;
  event_date?: string | null;
  guest_id?: string | null;
  guest_name?: string | null;
  group?: string | null;
  rsvp_status?: RsvpStatus | null;
  qr_data_url?: string | null;
  token?: string | null;
}

export interface InvitationSendResponse {
  sent_count: number;
  queued_count: number;
  skipped_count: number;
  tokens_generated?: number;
  test_mode: boolean;
  delivery_transport?: "ses" | "sqs" | "smtp" | "simulated";
  notice?: string | null;
  effective_recipient_override?: string | null;
  details: Array<Record<string, unknown>>;
}

export interface AgentSeatDiff {
  added_count: number;
  moved_count: number;
  removed_count: number;
  unchanged_count: number;
  diffs: GuestMoveDiff[];
}

export interface AgentChatResponse {
  reply: string;
  used_bedrock: boolean;
  actions_taken: Array<Record<string, unknown>>;
  seat_diff?: AgentSeatDiff | null;
  state_version: number;
  state: WeddingState;
}

export type AgentStreamEvent =
  | { type: "status"; provider: string; label: string }
  | { type: "tool_start"; tool_use_id: string; tool: string }
  | { type: "tool_end"; tool_use_id: string; tool: string; status: string }
  | { type: "text_delta"; delta: string }
  | { type: "done"; payload: AgentChatResponse };

export interface CreateWeddingRequest {
  wedding_name: string;
  couple_names?: string;
  event_date?: string;
  width: number;
  height: number;
  table_count: number;
  default_capacity: number;
  accessible_table_count: number;
  accessible_seats_per_table: number;
}

export interface ManualMoveResult {
  allowed: boolean;
  message: string;
  violations: ConstraintViolation[];
  updated_plan?: SeatingPlan | null;
}

export interface CsvImportRowError {
  row_number: number;
  column?: string | null;
  guest_id?: string | null;
  message: string;
}

export interface CsvImportResponse {
  success: boolean;
  imported_count: number;
  updated_count: number;
  errors: CsvImportRowError[];
  warnings: string[];
}
