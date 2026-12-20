import React, { useState } from "react";
import { Check, CheckCircle2, AlertTriangle, Sparkles, X } from "lucide-react";
import type { ProposalDiff, SeatingPlan, SolverWeights } from "../../types/wedding";

interface PlanMetricsPanelProps {
  approvedPlan?: SeatingPlan | null;
  draftProposal?: ProposalDiff | null;
  weights: SolverWeights;
  isBusy: boolean;
  onOptimise: (weights: SolverWeights, preserveExisting: boolean, asProposal: boolean) => void;
  onApproveProposal: () => void;
  onDiscardProposal: () => void;
}

export const PlanMetricsPanel: React.FC<PlanMetricsPanelProps> = ({
  approvedPlan,
  draftProposal,
  weights,
  isBusy,
  onOptimise,
  onApproveProposal,
  onDiscardProposal,
}) => {
  const [localWeights, setLocalWeights] = useState<SolverWeights>(weights);
  const [preserveExisting, setPreserveExisting] = useState(true);
  const [showDetails, setShowDetails] = useState(false);

  const displayedPlan = draftProposal?.proposed_plan ?? approvedPlan;
  const isInfeasible = displayedPlan?.solve_status === "INFEASIBLE";

  return (
    <div className="space-y-3">
      {/* Draft Proposal Diff */}
      {draftProposal && (
        <div
          className={`rounded-xl border p-3 space-y-2.5 ${
            isInfeasible ? "border-red-300 bg-red-50" : "border-amber-400 bg-amber-50"
          }`}
        >
          <div className="text-xs font-bold text-[#3D0F1C]">
            {isInfeasible ? "Cannot Seat Changes" : "Proposed Update"}
          </div>

          {!isInfeasible ? (
            <>
              <div className="grid grid-cols-4 gap-1 text-center text-[11px]">
                <div className="rounded bg-white py-1 border border-emerald-200">
                  <div className="font-bold text-emerald-700">+{draftProposal.added_count}</div>
                  <div className="text-[10px] text-stone-500">Added</div>
                </div>
                <div className="rounded bg-white py-1 border border-amber-200">
                  <div className="font-bold text-amber-700">{draftProposal.moved_count}</div>
                  <div className="text-[10px] text-stone-500">Moved</div>
                </div>
                <div className="rounded bg-white py-1 border border-rose-200">
                  <div className="font-bold text-rose-700">-{draftProposal.removed_count}</div>
                  <div className="text-[10px] text-stone-500">Out</div>
                </div>
                <div className="rounded bg-white py-1 border border-stone-200">
                  <div className="font-bold text-stone-800">{draftProposal.unchanged_count}</div>
                  <div className="text-[10px] text-stone-500">Kept</div>
                </div>
              </div>

              {draftProposal.diffs.filter((d) => d.change_type !== "unchanged").length > 0 && (
                <div className="max-h-32 overflow-y-auto rounded-lg border border-amber-200 bg-white divide-y divide-stone-100 text-[11px]">
                  {draftProposal.diffs
                    .filter((d) => d.change_type !== "unchanged")
                    .map((d) => (
                      <div key={d.guest_id} className="px-2 py-1 flex justify-between gap-2">
                        <span className="truncate">{d.guest_name}</span>
                        <span className="shrink-0 font-semibold">
                          {d.change_type === "added" && (
                            <span className="text-emerald-700">→ T{d.to_table_number}</span>
                          )}
                          {d.change_type === "moved" && (
                            <span className="text-amber-700">
                              T{d.from_table_number}→T{d.to_table_number}
                            </span>
                          )}
                          {d.change_type === "removed" && (
                            <span className="text-rose-700">Out</span>
                          )}
                        </span>
                      </div>
                    ))}
                </div>
              )}

              <div className="flex gap-2">
                <button
                  type="button"
                  onClick={onApproveProposal}
                  disabled={isBusy}
                  className="flex-1 inline-flex items-center justify-center gap-1 rounded-lg bg-emerald-700 hover:bg-emerald-800 text-white py-1.5 text-xs font-semibold"
                >
                  <Check className="w-3.5 h-3.5" />
                  Approve
                </button>
                <button
                  type="button"
                  onClick={onDiscardProposal}
                  disabled={isBusy}
                  className="inline-flex items-center justify-center gap-1 rounded-lg border border-stone-300 bg-white hover:bg-stone-50 text-stone-700 px-3 py-1.5 text-xs font-semibold"
                >
                  <X className="w-3.5 h-3.5" />
                  Discard
                </button>
              </div>
            </>
          ) : (
            <div className="space-y-2">
              <ul className="list-disc pl-4 text-xs text-red-900 space-y-1">
                {draftProposal.proposed_plan.infeasibility_reasons.map((r, i) => (
                  <li key={i}>{r}</li>
                ))}
              </ul>
              <button
                type="button"
                onClick={onDiscardProposal}
                className="w-full rounded-lg border border-red-300 bg-white py-1 text-xs font-semibold text-red-800"
              >
                Dismiss
              </button>
            </div>
          )}
        </div>
      )}

      {/* Minimal Plan Summary */}
      {displayedPlan && !isInfeasible && (
        <div className="rounded-xl border border-amber-900/12 bg-white p-3 space-y-2.5">
          <div className="flex items-center justify-between">
            <div className="font-display text-2xl font-bold text-[#3D0F1C] tabular-nums">
              {displayedPlan.metrics.overall_satisfaction_pct}% Fit
            </div>
            <span
              className={`inline-flex items-center gap-1 rounded-full px-2 py-0.5 text-[11px] font-semibold ${
                displayedPlan.hard_valid
                  ? "bg-emerald-100 text-emerald-900"
                  : "bg-red-100 text-red-900"
              }`}
            >
              {displayedPlan.hard_valid ? (
                <>
                  <CheckCircle2 className="w-3 h-3" /> Valid
                </>
              ) : (
                <>
                  <AlertTriangle className="w-3 h-3" /> Conflict
                </>
              )}
            </span>
          </div>

          <div className="grid grid-cols-2 gap-1.5 text-center text-[11px]">
            <div className="rounded-lg bg-[#FAF5EB] p-1.5">
              <div className="font-bold tabular-nums">
                {displayedPlan.metrics.groups_intact}/
                {displayedPlan.metrics.groups_total}
              </div>
              <div className="text-[10px] text-stone-500">Groups</div>
            </div>
            <div className="rounded-lg bg-[#FAF5EB] p-1.5">
              <div className="font-bold tabular-nums">
                {displayedPlan.metrics.warmth_requests_satisfied}/
                {displayedPlan.metrics.warmth_requests_total}
              </div>
              <div className="text-[10px] text-stone-500">Warmth</div>
            </div>
          </div>

          {!displayedPlan.hard_valid && (
            <div className="rounded-lg border border-red-300 bg-red-50 p-2 text-[11px] text-red-900 space-y-1">
              {displayedPlan.hard_violations.map((v, i) => (
                <div key={i}>
                  <strong>{v.code}:</strong> {v.message}
                </div>
              ))}
            </div>
          )}

          <button
            type="button"
            onClick={() => setShowDetails((s) => !s)}
            className="text-[11px] font-medium text-stone-500 hover:text-[#4A1221]"
          >
            {showDetails ? "Hide formula" : "How score is calculated"}
          </button>
          {showDetails && (
            <p className="text-[11px] text-stone-500 leading-relaxed">
              {displayedPlan.metrics.formula_explanation}
            </p>
          )}
        </div>
      )}

      {/* Minimal Solver Priorities */}
      <div className="rounded-xl border border-amber-900/12 bg-white p-3 space-y-2.5">
        <div className="text-[11px] font-bold uppercase tracking-wider text-stone-600">
          Solver Priorities
        </div>

        {(
          [
            { key: "group_weight", label: "Groups", max: 40 },
            { key: "warmth_weight", label: "Warmth", max: 40 },
            { key: "stability_weight", label: "Keep Seats", max: 50 },
          ] as Array<{ key: keyof SolverWeights; label: string; max: number }>
        ).map((item) => (
          <label key={item.key} className="block text-[11px]">
            <div className="flex justify-between text-stone-600">
              <span>{item.label}</span>
              <span className="font-semibold tabular-nums">{localWeights[item.key]}</span>
            </div>
            <input
              type="range"
              min={0}
              max={item.max}
              value={localWeights[item.key]}
              onChange={(e) =>
                setLocalWeights({ ...localWeights, [item.key]: Number(e.target.value) })
              }
              className="w-full accent-[#6B142B]"
            />
          </label>
        ))}

        {approvedPlan && (
          <label className="flex items-center gap-2 text-[11px] text-stone-600 cursor-pointer">
            <input
              type="checkbox"
              checked={preserveExisting}
              onChange={(e) => setPreserveExisting(e.target.checked)}
              className="rounded border-stone-300"
            />
            <span>Review changes as proposal</span>
          </label>
        )}

        <button
          type="button"
          disabled={isBusy}
          onClick={() =>
            onOptimise(localWeights, preserveExisting, Boolean(approvedPlan && preserveExisting))
          }
          className="w-full inline-flex items-center justify-center gap-1.5 rounded-lg bg-[#4A1221] hover:bg-[#61182C] text-amber-100 py-2 text-xs font-semibold transition disabled:opacity-50"
        >
          <Sparkles className="w-3.5 h-3.5 text-amber-300" />
          {isBusy ? "Solving..." : "Re-optimise"}
        </button>
      </div>
    </div>
  );
};
