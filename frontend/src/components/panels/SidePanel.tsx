import React from "react";
import { AlertCircle, ChevronRight, X } from "lucide-react";
import type {
  ClassifiedTable,
  ConstraintViolation,
  Guest,
  Opening,
  SeatingPlan,
  SolverWeights,
  TableConfig,
  WeddingState,
} from "../../types/wedding";
import { GuestDetailPanel } from "./GuestDetailPanel";
import { PlanMetricsPanel } from "./PlanMetricsPanel";
import { TableDetailPanel } from "./TableDetailPanel";
import { VenueConfigPanel } from "./VenueConfigPanel";

interface SidePanelProps {
  state: WeddingState;
  mode: "seating" | "venue" | "guests";
  showPlanDrawer: boolean;
  activePlan: SeatingPlan | null | undefined;
  selectedTableId: string | null;
  selectedGuestId: string | null;
  tableDragEnabled: boolean;
  manualError: { message: string; violations: ConstraintViolation[] } | null;
  isBusy: boolean;
  onCloseDrawer: () => void;
  onToggleTableDrag: () => void;
  onDismissManualError: () => void;
  onSelectTable: (tableId: string | null) => void;
  onSelectGuest: (guestId: string | null) => void;
  onManualMoveGuest: (guestId: string, targetTableId: string) => void;
  onUpdateTable: (table: TableConfig) => void;
  onDeleteTable: (tableId: string) => void;
  onUpdateVenue: (venue: WeddingState["venue"]) => void;
  onAddTable: (table: TableConfig) => void;
  onAddOpening: (opening: Opening) => void;
  onDeleteOpening: (openingId: string) => void;
  onSaveGuest: (guest: Guest) => void;
  onOptimise: (weights: SolverWeights, preserveExisting: boolean, asProposal: boolean) => void;
  onApproveProposal: () => void;
  onDiscardProposal: () => void;
}

export const SidePanel: React.FC<SidePanelProps> = ({
  state,
  mode,
  showPlanDrawer,
  activePlan,
  selectedTableId,
  selectedGuestId,
  tableDragEnabled,
  manualError,
  isBusy,
  onCloseDrawer,
  onToggleTableDrag,
  onDismissManualError,
  onSelectTable,
  onSelectGuest,
  onManualMoveGuest,
  onUpdateTable,
  onDeleteTable,
  onUpdateVenue,
  onAddTable,
  onAddOpening,
  onDeleteOpening,
  onSaveGuest,
  onOptimise,
  onApproveProposal,
  onDiscardProposal,
}) => {
  const selectedTable: ClassifiedTable | undefined = state.classified_tables.find(
    (t) => t.table_id === selectedTableId
  );
  const selectedGuest: Guest | undefined = state.guests.find(
    (g) => g.guest_id === selectedGuestId
  );

  const hasProposal = Boolean(state.draft_proposal);
  const shouldOpen = Boolean(
    selectedGuest ||
      selectedTable ||
      mode === "venue" ||
      showPlanDrawer ||
      hasProposal ||
      manualError
  );

  if (!shouldOpen) return null;

  const guestsAtSelectedTable = selectedTable
    ? state.guests
        .filter((g) => activePlan?.assignments[g.guest_id] === selectedTable.table_id)
        .sort((a, b) => a.guest_id.localeCompare(b.guest_id))
    : [];

  return (
    <aside className="fixed top-14 right-3 bottom-14 z-30 w-[335px] max-w-[calc(100vw-24px)] rounded-2xl bg-[#FAF4E8]/95 backdrop-blur-md border border-amber-400/35 shadow-2xl flex flex-col overflow-hidden">
      {/* Minimal Drawer Header */}
      <div className="px-3.5 py-2 border-b border-amber-900/10 flex items-center justify-between text-[11px] text-stone-600 bg-[#F3E9D6]/70 shrink-0">
        <div className="flex items-center gap-1 min-w-0">
          {selectedGuest ? (
            <>
              {selectedTable && (
                <button
                  type="button"
                  onClick={() => onSelectGuest(null)}
                  className="font-semibold text-[#4A1221] hover:underline"
                >
                  Table {selectedTable.table_number}
                </button>
              )}
              <ChevronRight className="w-3 h-3 shrink-0" />
              <span className="font-semibold text-stone-800 truncate">{selectedGuest.name}</span>
            </>
          ) : selectedTable ? (
            <span className="font-semibold text-[#4A1221]">
              Table {selectedTable.table_number}
            </span>
          ) : mode === "venue" ? (
            <span className="font-semibold text-[#4A1221]">Venue Layout</span>
          ) : (
            <span className="font-semibold text-[#4A1221]">Seating Plan</span>
          )}
        </div>
        <button
          type="button"
          onClick={onCloseDrawer}
          className="p-1 rounded-lg text-stone-500 hover:bg-black/5 hover:text-stone-800"
          aria-label="Close panel"
        >
          <X className="w-4 h-4" />
        </button>
      </div>

      {/* Scrollable Drawer Body */}
      <div className="flex-1 overflow-y-auto p-3.5 space-y-3.5">
        {manualError && (
          <div className="rounded-xl border border-red-400 bg-red-50 p-3 shadow-sm">
            <div className="flex items-start justify-between gap-2">
              <div className="flex items-center gap-1.5 text-xs font-bold text-red-900">
                <AlertCircle className="w-4 h-4 text-red-600 shrink-0" />
                Manual Move Blocked
              </div>
              <button
                type="button"
                onClick={onDismissManualError}
                className="text-[11px] font-semibold text-red-700 hover:underline"
              >
                Dismiss
              </button>
            </div>
            <p className="mt-1 text-xs text-red-800">{manualError.message}</p>
            {manualError.violations.length > 0 && (
              <ul className="mt-1.5 space-y-1 text-[11px] text-red-900">
                {manualError.violations.map((v, i) => (
                  <li key={i} className="rounded bg-white/90 px-2 py-1 border border-red-200">
                    <strong>{v.code}:</strong> {v.message}
                  </li>
                ))}
              </ul>
            )}
          </div>
        )}

        {selectedGuest ? (
          <GuestDetailPanel
            guest={selectedGuest}
            allGuests={state.guests}
            classifiedTables={state.classified_tables}
            assignedTableId={activePlan?.assignments[selectedGuest.guest_id]}
            onSelectTable={(tid) => {
              onSelectGuest(null);
              onSelectTable(tid);
            }}
            onSaveGuest={onSaveGuest}
            onManualMoveGuest={onManualMoveGuest}
          />
        ) : selectedTable ? (
          <TableDetailPanel
            table={selectedTable}
            allTables={state.classified_tables}
            guestsAtTable={guestsAtSelectedTable}
            venueEditMode={tableDragEnabled}
            onSelectGuest={(gid) => onSelectGuest(gid)}
            onManualMoveGuest={onManualMoveGuest}
            onUpdateTable={onUpdateTable}
            onDeleteTable={onDeleteTable}
          />
        ) : mode === "venue" ? (
          <VenueConfigPanel
            venue={state.venue}
            tableDragEnabled={tableDragEnabled}
            onToggleTableDrag={onToggleTableDrag}
            onUpdateVenue={onUpdateVenue}
            onAddTable={onAddTable}
            onAddOpening={onAddOpening}
            onDeleteOpening={onDeleteOpening}
          />
        ) : (
          <PlanMetricsPanel
            approvedPlan={state.approved_plan}
            draftProposal={state.draft_proposal}
            weights={state.solver_weights}
            isBusy={isBusy}
            onOptimise={onOptimise}
            onApproveProposal={onApproveProposal}
            onDiscardProposal={onDiscardProposal}
          />
        )}
      </div>
    </aside>
  );
};
