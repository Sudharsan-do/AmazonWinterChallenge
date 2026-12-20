from __future__ import annotations

from typing import Any, Literal, Optional
from pydantic import BaseModel, Field, field_validator, model_validator


EnvZone = Literal["draught", "warm"]
WallSide = Literal["north", "south", "west", "east"]
OpeningKind = Literal["window", "entrance"]
RsvpStatus = Literal["confirmed", "pending", "declined"]
PreferenceStrength = Literal["none", "normal", "strong"]
PlanStatus = Literal["unplanned", "draft", "approved"]


class Opening(BaseModel):
    """A window or entrance/exit along a perimeter wall of the rectangular venue."""

    opening_id: str
    label: str
    kind: OpeningKind
    wall: WallSide
    offset: float = Field(ge=0.0)
    length: float = Field(gt=0.0, le=30.0)


class HeatSource(BaseModel):
    """An indoor hearth stove or radiant heater contributing warmth to the thermal PDE."""

    heater_id: str
    label: str
    x: float = Field(ge=0.0)
    y: float = Field(ge=0.0)
    power: float = Field(default=3.5, ge=0.0, le=15.0)


class EnvThresholds(BaseModel):
    """Configurable distance & temperature thresholds for Draught vs Warm classification."""

    draught_distance: float = Field(default=3.0, ge=0.0, le=30.0)
    exterior_temp_c: float = Field(default=4.0, ge=-20.0, le=20.0)
    indoor_target_c: float = Field(default=22.5, ge=15.0, le=30.0)
    draught_temp_c: float = Field(default=19.2, ge=0.0, le=28.0)


class TableConfig(BaseModel):
    """Configuration for a round dining table inside the venue."""

    table_id: str
    table_number: int = Field(ge=1)
    name: Optional[str] = None
    x: float = Field(ge=0.0)
    y: float = Field(ge=0.0)
    capacity: int = Field(default=7, ge=1, le=40)
    accessible_seats: int = Field(default=0, ge=0, le=40)
    env_override: Optional[EnvZone] = None

    @model_validator(mode="after")
    def validate_accessible_seats(self) -> "TableConfig":
        if self.accessible_seats > self.capacity:
            raise ValueError(
                f"Table {self.table_number}: accessible_seats ({self.accessible_seats}) "
                f"cannot exceed capacity ({self.capacity})"
            )
        return self


class ClassifiedTable(TableConfig):
    """Table enriched with 2D thermal physics estimates and environmental classification."""

    auto_env: EnvZone
    effective_env: EnvZone
    temperature_c: float = 21.5
    effective_temp_c: float = 21.5
    thermal_comfort: float = 1.0
    nearest_opening_distance: Optional[float] = None
    nearest_opening_id: Optional[str] = None
    nearest_opening_label: Optional[str] = None


class ThermalField(BaseModel):
    """2D steady-state temperature field solved across the venue floor (in °C)."""

    nx: int
    ny: int
    min_temp_c: float
    max_temp_c: float
    grid: list[list[float]]


class VenueConfig(BaseModel):
    """Rectangular winter wedding hall configuration."""

    width: float = Field(default=56.0, ge=10.0, le=90.0)
    height: float = Field(default=44.0, ge=8.0, le=70.0)
    table_radius: float = Field(default=1.0, ge=0.2, le=3.0)
    mandap_wall: WallSide = "north"
    thresholds: EnvThresholds = Field(default_factory=EnvThresholds)
    openings: list[Opening] = Field(default_factory=list)
    heaters: list[HeatSource] = Field(default_factory=list)
    tables: list[TableConfig] = Field(default_factory=list)


class Guest(BaseModel):
    """Guest profile and seating constraints/preferences."""

    guest_id: str
    name: str
    email: Optional[str] = None
    group: Optional[str] = None
    group_priority: PreferenceStrength = "normal"
    rsvp_status: RsvpStatus = "confirmed"
    wheelchair_required: bool = False
    draught_free_required: bool = False
    must_not_sit_with: list[str] = Field(default_factory=list)
    role_note: Optional[str] = None
    auth_token: Optional[str] = None

    @field_validator("name", mode="before")
    @classmethod
    def strip_name(cls, v: str) -> str:
        if not isinstance(v, str) or not v.strip():
            raise ValueError("Guest name cannot be empty")
        return v.strip()

    @field_validator("email", "group", "role_note", "auth_token", mode="before")
    @classmethod
    def normalize_optional_str(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            return None
        s = str(v).strip()
        return s if s else None


class SolverWeights(BaseModel):
    """Configurable weights for soft preferences in the optimisation objective."""

    group_weight: int = Field(default=10, ge=0, le=100)
    warmth_weight: int = Field(default=6, ge=0, le=100)
    stability_weight: int = Field(default=15, ge=0, le=100)
    singleton_weight: int = Field(default=3, ge=0, le=50)
    time_limit_seconds: float = Field(default=6.0, ge=1.0, le=60.0)


class ConstraintViolation(BaseModel):
    """Detailed record of a hard or soft constraint violation."""

    code: str
    severity: Literal["hard", "soft"]
    message: str
    guest_ids: list[str] = Field(default_factory=list)
    table_ids: list[str] = Field(default_factory=list)


class SoftPreferenceDetail(BaseModel):
    """Individual evaluated soft objective item."""

    category: Literal["group", "warmth", "stability"]
    subject: str
    strength: PreferenceStrength
    satisfied: bool
    satisfaction_ratio: float = Field(ge=0.0, le=1.0)
    detail: str


class TableSummary(BaseModel):
    """Occupancy and accessibility summary for one table in a seating plan."""

    table_id: str
    table_number: int
    capacity: int
    occupancy: int
    seats_used: int = 0
    wheelchair_count: int = 0
    unoccupied_seats: int
    accessible_seats: int
    accessible_used: int
    effective_env: EnvZone
    guest_ids: list[str]


class PreferenceMetrics(BaseModel):
    """Transparent summary of hierarchical Tier 1 & soft objective satisfaction."""

    overall_satisfaction_pct: float
    formula_explanation: str
    earned_weight: float
    total_possible_weight: float
    tier2_thermal_pct: float = 100.0
    tier3_social_pct: float = 100.0
    groups_total: int
    groups_intact: int
    warmth_requests_total: int
    warmth_requests_satisfied: int
    stability_applicable: int
    stability_preserved: int


class SeatingPlan(BaseModel):
    """Complete seating arrangement with validation and preference evaluation."""

    plan_id: str
    status: Literal["draft", "approved"]
    created_at: str
    updated_at: str
    solve_status: Literal["OPTIMAL", "FEASIBLE", "INFEASIBLE", "MANUAL"]
    solve_time_ms: int = 0
    assignments: dict[str, str] = Field(default_factory=dict)
    table_summaries: list[TableSummary] = Field(default_factory=list)
    total_confirmed_guests: int = 0
    total_capacity: int = 0
    unoccupied_seats_total: int = 0
    hard_valid: bool = True
    hard_violations: list[ConstraintViolation] = Field(default_factory=list)
    satisfied_preferences: list[SoftPreferenceDetail] = Field(default_factory=list)
    unsatisfied_preferences: list[SoftPreferenceDetail] = Field(default_factory=list)
    metrics: PreferenceMetrics
    infeasibility_reasons: list[str] = Field(default_factory=list)
    weights_used: SolverWeights = Field(default_factory=SolverWeights)


class GuestMoveDiff(BaseModel):
    """Change record for a guest between the approved plan and a proposed re-optimisation."""

    guest_id: str
    guest_name: str
    group: Optional[str] = None
    from_table_id: Optional[str] = None
    from_table_number: Optional[int] = None
    to_table_id: Optional[str] = None
    to_table_number: Optional[int] = None
    change_type: Literal["added", "moved", "removed", "unchanged"]


class ProposalDiff(BaseModel):
    """Reviewable diff between existing approved plan and proposed re-optimised plan."""

    previous_plan_id: Optional[str] = None
    proposed_plan: SeatingPlan
    added_count: int
    moved_count: int
    removed_count: int
    unchanged_count: int
    diffs: list[GuestMoveDiff]
    added_guest_ids: list[str] = Field(default_factory=list)
    previous_rsvp_statuses: dict[str, RsvpStatus] = Field(default_factory=dict)


class WeddingMetadataUpdate(BaseModel):
    """Fields to create or update the wedding reception metadata."""

    wedding_name: str = Field(min_length=1, max_length=120)
    couple_names: str = Field(default="", max_length=120)
    event_date: str = Field(default="", max_length=40)


class CreateWeddingRequest(BaseModel):
    """Request to create a fresh custom wedding reception."""

    wedding_name: str = Field(min_length=1, max_length=120)
    couple_names: str = Field(default="", max_length=120)
    event_date: str = Field(default="", max_length=40)
    width: float = Field(default=56.0, ge=10.0, le=90.0)
    height: float = Field(default=44.0, ge=8.0, le=70.0)
    table_count: int = Field(default=60, ge=1, le=120)
    default_capacity: int = Field(default=7, ge=4, le=40)
    accessible_table_count: int = Field(default=14, ge=0, le=120)
    accessible_seats_per_table: int = Field(default=2, ge=0, le=20)


class ManualMoveRequest(BaseModel):
    """Request to move a guest to a target table (or swap two guests)."""

    guest_id: str
    target_table_id: str
    swap_with_guest_id: Optional[str] = None
    apply_to: Literal["approved", "draft"] = "approved"


class ManualMoveResult(BaseModel):
    """Outcome of a manual move attempt with strict hard-constraint validation."""

    allowed: bool
    message: str
    violations: list[ConstraintViolation] = Field(default_factory=list)
    updated_plan: Optional[SeatingPlan] = None


class OptimiseRequest(BaseModel):
    """Trigger optimisation (either fresh or re-optimise preserving existing seats)."""

    weights: Optional[SolverWeights] = None
    preserve_existing: bool = True
    as_proposal: bool = False


class CsvImportRowError(BaseModel):
    """Validation error on a specific row/column of an uploaded CSV/Excel file."""

    row_number: int
    column: Optional[str] = None
    guest_id: Optional[str] = None
    message: str


class CsvImportResponse(BaseModel):
    """Result of CSV/Excel guest import validation and persistence."""

    success: bool
    imported_count: int
    updated_count: int
    errors: list[CsvImportRowError] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)


class LateRsvpRequest(BaseModel):
    """Batch late-RSVP update: add new guests or change RSVP status of existing guests."""

    new_guests: list[Guest] = Field(default_factory=list)
    status_updates: dict[str, RsvpStatus] = Field(default_factory=dict)
    weights: Optional[SolverWeights] = None


class WeddingState(BaseModel):
    """Full persisted local state of the Shaadi Seating Solver."""

    wedding_id: str
    wedding_name: str
    couple_names: str
    event_date: str
    is_demo: bool
    updated_at: str
    version: int = 1
    owner_sub: Optional[str] = None
    venue: VenueConfig
    thermal_field: Optional[ThermalField] = None
    classified_tables: list[ClassifiedTable]
    guests: list[Guest]
    approved_plan: Optional[SeatingPlan] = None
    draft_proposal: Optional[ProposalDiff] = None
    solver_weights: SolverWeights


class StateDeltaEvent(BaseModel):
    """Immutable delta-only state transition record enabling O(k) rollback."""

    version: int
    parent_version: Optional[int] = None
    action: str
    actor: str = "user"
    summary: str
    forward_patch: dict[str, Any] = Field(default_factory=dict)
    inverse_patch: dict[str, Any] = Field(default_factory=dict)
    reverted_version: Optional[int] = None
    created_at: str


class StateHistorySummary(BaseModel):
    """Lightweight timeline entry returned to UI / Strands Agent (omits raw patches unless requested)."""

    version: int
    parent_version: Optional[int] = None
    action: str
    actor: str
    summary: str
    changed_keys: list[str] = Field(default_factory=list)
    reverted_version: Optional[int] = None
    created_at: str


class RollbackRequest(BaseModel):
    """Request to roll back wedding state to an earlier version using stored inverse deltas."""

    target_version: int = Field(ge=1)
    reason: str = "User requested rollback"


InviteStatus = Literal["not_sent", "queued", "sent", "bounced", "revoked"]


class GuestPassRecord(BaseModel):
    """Authorization-only QR pass metadata for a guest (never encodes table/seat)."""

    guest_id: str
    wedding_id: str
    pass_version: int = 1
    jti: str
    invite_status: InviteStatus = "not_sent"
    last_sent_at: Optional[str] = None
    last_sent_to: Optional[str] = None
    checked_in_at: Optional[str] = None


class InvitationSendRequest(BaseModel):
    """Send email invitations containing acceptance buttons and QR codes."""

    scope: Literal["all", "all_confirmed", "unsent_only", "group", "specific"] = "all"
    group_name: Optional[str] = None
    guest_ids: list[str] = Field(default_factory=list)


class InvitationSendResponse(BaseModel):
    """Outcome of queuing or sending invitation emails."""

    sent_count: int
    queued_count: int
    skipped_count: int
    tokens_generated: int = 0
    test_mode: bool
    delivery_transport: Literal["ses", "sqs", "smtp", "simulated"] = "simulated"
    notice: Optional[str] = None
    effective_recipient_override: Optional[str] = None
    details: list[dict[str, Any]] = Field(default_factory=list)


class PublicRsvpInfoResponse(BaseModel):
    """Public invitation RSVP view verified by the guest's signed DB token."""

    valid: bool
    reason: str
    wedding_name: Optional[str] = None
    couple_names: Optional[str] = None
    event_date: Optional[str] = None
    guest_id: Optional[str] = None
    guest_name: Optional[str] = None
    group: Optional[str] = None
    rsvp_status: Optional[RsvpStatus] = None
    qr_data_url: Optional[str] = None
    token: Optional[str] = None


class PublicRsvpRespondRequest(BaseModel):
    """Guest self-service RSVP response using their email invitation token."""

    token: str
    response: Literal["confirmed", "declined"]


class QrVerifyRequest(BaseModel):
    """Verify an authorization-only QR pass token at gate check-in."""

    token: str
    mark_checked_in: bool = True


class QrVerifyResponse(BaseModel):
    """Admin QR scan verification result (confirms guest & marks check-in)."""

    authorized: bool
    reason: str
    wedding_id: Optional[str] = None
    guest_id: Optional[str] = None
    guest_name: Optional[str] = None
    group: Optional[str] = None
    previous_rsvp_status: Optional[RsvpStatus] = None
    rsvp_status: Optional[RsvpStatus] = None
    auto_seated: bool = False
    checked_in_at: Optional[str] = None


class AgentChatRequest(BaseModel):
    """Conversational instruction sent to the AWS Strands Wedding Operations Agent."""

    message: str = Field(min_length=1, max_length=4000)
    history: list[dict[str, str]] = Field(default_factory=list)


class AgentChatResponse(BaseModel):
    """Agent reply plus structured tool actions and resulting state."""

    reply: str
    used_bedrock: bool = False
    actions_taken: list[dict[str, Any]] = Field(default_factory=list)
    state_version: int
    state: WeddingState


class OtpRequestPayload(BaseModel):
    """Request a 6-digit login verification code for an organizer Gmail/email."""

    email: str = Field(min_length=3, max_length=254)


class OtpRequestResponse(BaseModel):
    """Outcome of dispatching an organizer verification code."""

    sent: bool
    email: str
    delivery_transport: str
    expires_in_seconds: int
    test_mode_hint: Optional[str] = None


class OtpVerifyPayload(BaseModel):
    """Verify the 6-digit email OTP code and issue an organizer session JWT."""

    email: str = Field(min_length=3, max_length=254)
    code: str = Field(min_length=4, max_length=12)


class OtpVerifyResponse(BaseModel):
    """Authenticated organizer session token issued after OTP verification."""

    authenticated: bool
    access_token: str
    expires_in_seconds: int
    user: dict[str, Any]
