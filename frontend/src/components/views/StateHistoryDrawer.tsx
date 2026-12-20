import React, { useEffect, useState } from "react";
import { ChevronDown, ChevronRight, History, RotateCcw, X } from "lucide-react";
import { api } from "../../api/client";
import type {
  StateDeltaEvent,
  StateHistorySummary,
  WeddingState,
} from "../../types/wedding";

interface StateHistoryDrawerProps {
  currentVersion: number;
  onClose: () => void;
  onRolledBack: (next: WeddingState) => void;
}

export const StateHistoryDrawer: React.FC<StateHistoryDrawerProps> = ({
  currentVersion,
  onClose,
  onRolledBack,
}) => {
  const [events, setEvents] = useState<StateHistorySummary[]>([]);
  const [expandedVer, setExpandedVer] = useState<number | null>(null);
  const [eventDetails, setEventDetails] = useState<Record<number, StateDeltaEvent>>({});
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState<string | null>(null);

  const loadHistory = async () => {
    try {
      const list = await api.getStateHistory(40);
      setEvents(list);
    } catch (ex) {
      setErr(ex instanceof Error ? ex.message : "Failed to load history.");
    }
  };

  useEffect(() => {
    void loadHistory();
  }, [currentVersion]);

  const toggleInspect = async (version: number) => {
    if (expandedVer === version) {
      setExpandedVer(null);
      return;
    }
    setExpandedVer(version);
    if (!eventDetails[version]) {
      try {
        const detail = await api.getStateEvent(version);
        setEventDetails((prev) => ({ ...prev, [version]: detail }));
      } catch {
        // ignore
      }
    }
  };

  const handleRollback = async (targetVersion: number) => {
    setBusy(true);
    setErr(null);
    try {
      const restored = await api.rollbackState(
        targetVersion,
        `Rolled back via Timeline UI to v${targetVersion}`
      );
      onRolledBack(restored);
      await loadHistory();
    } catch (ex) {
      setErr(ex instanceof Error ? ex.message : "Rollback failed.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="fixed top-14 right-3 bottom-3 z-40 w-[410px] max-w-[calc(100vw-24px)] rounded-2xl border border-[#C9A96E]/65 bg-[#FAF5EB] shadow-2xl flex flex-col overflow-hidden">
      <div className="bg-[#3D0F1C] px-4 py-3 text-amber-50 flex items-center justify-between border-b border-amber-400/30">
        <div className="flex items-center gap-2">
          <History className="w-4 h-4 text-amber-300" />
          <div>
            <div className="text-sm font-bold text-amber-100">
              Delta State Timeline
            </div>
            <div className="text-[10px] text-amber-200/80">
              Stores only changes per version · Current v{currentVersion}
            </div>
          </div>
        </div>
        <button
          type="button"
          onClick={onClose}
          className="p-1 rounded-lg hover:bg-white/10 text-amber-200"
        >
          <X className="w-4 h-4" />
        </button>
      </div>

      {err && (
        <div className="m-3 rounded-lg bg-rose-50 border border-rose-200 px-3 py-2 text-xs text-rose-800">
          {err}
        </div>
      )}

      <div className="flex-1 overflow-y-auto p-3 space-y-2 text-xs">
        {events.map((ev) => {
          const isCurrent = ev.version === currentVersion;
          const isExpanded = expandedVer === ev.version;
          const detail = eventDetails[ev.version];
          return (
            <div
              key={ev.version}
              className={`rounded-xl border p-2.5 bg-white ${
                isCurrent ? "border-[#4A1221] ring-1 ring-[#4A1221]/20" : "border-stone-200"
              }`}
            >
              <div className="flex items-start justify-between gap-2">
                <button
                  type="button"
                  onClick={() => void toggleInspect(ev.version)}
                  className="flex items-start gap-1.5 text-left flex-1"
                >
                  {isExpanded ? (
                    <ChevronDown className="w-3.5 h-3.5 mt-0.5 text-stone-500 shrink-0" />
                  ) : (
                    <ChevronRight className="w-3.5 h-3.5 mt-0.5 text-stone-500 shrink-0" />
                  )}
                  <div>
                    <div className="font-semibold text-[#2D1E17]">
                      <span className="font-mono text-[#4A1221]">v{ev.version}</span> ·{" "}
                      {ev.summary}
                    </div>
                    <div className="text-[10px] text-stone-500 mt-0.5">
                      {ev.actor} · {ev.action}
                      {ev.changed_keys.length > 0 &&
                        ` · Δ [${ev.changed_keys.join(", ")}]`}
                    </div>
                  </div>
                </button>

                {!isCurrent && (
                  <button
                    type="button"
                    disabled={busy}
                    onClick={() => void handleRollback(ev.version)}
                    className="inline-flex items-center gap-1 rounded-lg bg-amber-100 hover:bg-amber-200 px-2 py-1 text-[10px] font-semibold text-[#4A1221] shrink-0"
                  >
                    <RotateCcw className="w-3 h-3" />
                    Restore
                  </button>
                )}
              </div>

              {isExpanded && detail && (
                <pre className="mt-2 max-h-48 overflow-auto rounded-lg bg-stone-900 text-amber-100 p-2 text-[10px]">
                  {JSON.stringify(detail.forward_patch, null, 2)}
                </pre>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
};
