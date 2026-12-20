import React, { useMemo, useState } from "react";
import { CalendarPlus, Plus, Sparkles, UserMinus, X } from "lucide-react";
import type { Guest, RsvpStatus } from "../../types/wedding";

interface LateRsvpModalProps {
  guests: Guest[];
  isBusy: boolean;
  onClose: () => void;
  onSubmitLateRsvp: (payload: {
    new_guests: Guest[];
    status_updates: Record<string, RsvpStatus>;
  }) => Promise<void>;
}

export const LateRsvpModal: React.FC<LateRsvpModalProps> = ({
  guests,
  isBusy,
  onClose,
  onSubmitLateRsvp,
}) => {
  const pendingGuests = useMemo(
    () => guests.filter((g) => g.rsvp_status === "pending"),
    [guests]
  );
  const confirmedGuests = useMemo(
    () => guests.filter((g) => g.rsvp_status === "confirmed"),
    [guests]
  );

  const [statusUpdates, setStatusUpdates] = useState<Record<string, RsvpStatus>>({});
  const [newGuests, setNewGuests] = useState<Guest[]>([]);
  const [cancelSearch, setCancelSearch] = useState("");
  const [newName, setNewName] = useState("");
  const [newFamily, setNewFamily] = useState("Late Guest Family");
  const [newWc, setNewWc] = useState(false);
  const [newDf, setNewDf] = useState(false);

  const nextIdCounter = useMemo(() => {
    let maxN = guests.length + newGuests.length;
    for (const g of guests) {
      const m = g.guest_id.match(/\d+/);
      if (m) maxN = Math.max(maxN, Number(m[0]));
    }
    return maxN + 1 + newGuests.length;
  }, [guests, newGuests.length]);

  const confirmAllPending = () => {
    const next: Record<string, RsvpStatus> = { ...statusUpdates };
    for (const pg of pendingGuests) {
      next[pg.guest_id] = "confirmed";
    }
    setStatusUpdates(next);
  };

  const addQuickGuest = () => {
    if (!newName.trim()) return;
    const gid = `G-${String(nextIdCounter).padStart(3, "0")}`;
    setNewGuests((prev) => [
      ...prev,
      {
        guest_id: gid,
        name: newName.trim(),
        group: newFamily.trim() || null,
        group_priority: "strong",
        rsvp_status: "confirmed",
        wheelchair_required: newWc,
        draught_free_required: newDf,
        must_not_sit_with: [],
        role_note: "Late RSVP Confirmation",
      },
    ]);
    setNewName("");
    setNewWc(false);
    setNewDf(false);
  };

  const matchingConfirmed = useMemo(() => {
    const q = cancelSearch.trim().toLowerCase();
    if (!q) return confirmedGuests;
    return confirmedGuests.filter(
      (g) =>
        g.name.toLowerCase().includes(q) ||
        g.guest_id.toLowerCase().includes(q) ||
        (g.group && g.group.toLowerCase().includes(q))
    );
  }, [confirmedGuests, cancelSearch]);

  const handleSubmit = async () => {
    await onSubmitLateRsvp({
      new_guests: newGuests,
      status_updates: statusUpdates,
    });
    onClose();
  };

  const pendingSelectedCount = pendingGuests.filter(
    (g) => statusUpdates[g.guest_id] === "confirmed"
  ).length;
  const cancelledCount = Object.values(statusUpdates).filter((v) => v === "declined").length;

  return (
    <div className="fixed inset-0 z-40 bg-[#0A1424]/75 backdrop-blur-sm flex items-center justify-center p-4">
      <div className="w-full max-w-2xl bg-[#FAF5EB] rounded-2xl border border-amber-400/40 shadow-2xl overflow-hidden flex flex-col max-h-[90vh]">
        <div className="bg-[#3D0F1C] px-5 py-3.5 text-amber-50 flex items-center justify-between border-b border-amber-400/30">
          <div className="flex items-center gap-2.5">
            <CalendarPlus className="w-5 h-5 text-amber-300" />
            <div>
              <h2 className="font-display text-2xl font-bold text-amber-100">
                Late RSVP & Cancellation Re-optimisation
              </h2>
              <p className="text-xs text-amber-200/80">
                Generates a reviewable proposal preserving existing seats wherever possible.
              </p>
            </div>
          </div>
          <button
            type="button"
            onClick={onClose}
            className="p-1.5 rounded-lg text-amber-200 hover:bg-white/10"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        <div className="p-5 overflow-y-auto space-y-5 text-xs">
          {/* Pending Guests Section */}
          <div className="rounded-xl border border-amber-900/15 bg-white p-3.5 space-y-2.5">
            <div className="flex items-center justify-between">
              <div>
                <h3 className="font-bold text-sm text-[#3D0F1C]">
                  Pending Guests Confirming Late ({pendingGuests.length})
                </h3>
                <p className="text-[11px] text-stone-500">
                  Toggle guests from Pending to Confirmed attendance.
                </p>
              </div>
              {pendingGuests.length > 0 && (
                <button
                  type="button"
                  onClick={confirmAllPending}
                  className="rounded-lg bg-amber-100 hover:bg-amber-200 border border-amber-400/50 px-3 py-1.5 font-semibold text-[#4A1221] transition"
                >
                  Confirm All {pendingGuests.length} Pending
                </button>
              )}
            </div>

            {pendingGuests.length === 0 ? (
              <p className="text-stone-500 italic">No pending guests currently in the roster.</p>
            ) : (
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-1.5 max-h-48 overflow-y-auto pr-1">
                {pendingGuests.map((pg) => {
                  const checked = statusUpdates[pg.guest_id] === "confirmed";
                  return (
                    <label
                      key={pg.guest_id}
                      className={`flex items-center gap-2 rounded-lg border px-2.5 py-1.5 cursor-pointer transition ${
                        checked
                          ? "bg-emerald-50 border-emerald-300 text-emerald-900"
                          : "bg-[#FCF9F2] border-stone-200"
                      }`}
                    >
                      <input
                        type="checkbox"
                        checked={checked}
                        onChange={(e) => {
                          const next = { ...statusUpdates };
                          if (e.target.checked) next[pg.guest_id] = "confirmed";
                          else delete next[pg.guest_id];
                          setStatusUpdates(next);
                        }}
                      />
                      <span className="font-medium truncate">{pg.name}</span>
                      <span className="ml-auto flex items-center gap-1 shrink-0">
                        {pg.wheelchair_required && (
                          <span className="rounded bg-teal-100 px-1 py-0.5 text-[9px] font-semibold text-teal-900">
                            WC
                          </span>
                        )}
                        {pg.draught_free_required && (
                          <span className="rounded bg-sky-100 px-1 py-0.5 text-[9px] font-semibold text-sky-900">
                            No-Draught
                          </span>
                        )}
                        <span className="text-[10px] text-stone-500">
                          {pg.group ?? pg.guest_id}
                        </span>
                      </span>
                    </label>
                  );
                })}
              </div>
            )}
          </div>

          {/* Add brand-new late guests */}
          <div className="rounded-xl border border-amber-900/15 bg-white p-3.5 space-y-2.5">
            <h3 className="font-bold text-sm text-[#3D0F1C]">Add New Late-Confirming Guests</h3>
            <div className="grid grid-cols-1 sm:grid-cols-3 gap-2">
              <input
                type="text"
                value={newName}
                onChange={(e) => setNewName(e.target.value)}
                placeholder="Guest full name"
                className="rounded border border-stone-300 px-2.5 py-1.5"
              />
              <input
                type="text"
                value={newFamily}
                onChange={(e) => setNewFamily(e.target.value)}
                placeholder="Family / social group"
                className="rounded border border-stone-300 px-2.5 py-1.5"
              />
              <button
                type="button"
                onClick={addQuickGuest}
                className="inline-flex items-center justify-center gap-1 rounded-lg bg-[#4A1221] hover:bg-[#61182C] text-amber-100 font-semibold py-1.5"
              >
                <Plus className="w-3.5 h-3.5" />
                Queue Guest
              </button>
            </div>
            <div className="flex items-center gap-4 text-[11px] text-stone-600">
              <label className="inline-flex items-center gap-1.5 cursor-pointer">
                <input type="checkbox" checked={newWc} onChange={(e) => setNewWc(e.target.checked)} />
                Wheelchair accessible (uses 2 seats)
              </label>
              <label className="inline-flex items-center gap-1.5 cursor-pointer">
                <input type="checkbox" checked={newDf} onChange={(e) => setNewDf(e.target.checked)} />
                Draught-free required
              </label>
            </div>
            {newGuests.length > 0 && (
              <div className="flex flex-wrap gap-1.5 pt-1">
                {newGuests.map((ng) => (
                  <span
                    key={ng.guest_id}
                    className="inline-flex items-center gap-1 rounded-full bg-emerald-100 border border-emerald-300 px-2.5 py-0.5 text-[11px] font-medium text-emerald-900"
                  >
                    {ng.name} ({ng.group})
                    <button
                      type="button"
                      onClick={() =>
                        setNewGuests((prev) => prev.filter((x) => x.guest_id !== ng.guest_id))
                      }
                      className="font-bold hover:text-red-700"
                    >
                      ×
                    </button>
                  </span>
                ))}
              </div>
            )}
          </div>

          {/* Cancellations */}
          <div className="rounded-xl border border-amber-900/15 bg-white p-3.5 space-y-2">
            <div className="flex items-center justify-between gap-2">
              <h3 className="font-bold text-sm text-[#3D0F1C] flex items-center gap-1.5">
                <UserMinus className="w-4 h-4 text-rose-700" />
                Record Cancellations ({matchingConfirmed.length}/{confirmedGuests.length})
              </h3>
              <input
                type="text"
                value={cancelSearch}
                onChange={(e) => setCancelSearch(e.target.value)}
                placeholder="Filter by name, group, ID..."
                className="rounded border border-stone-300 px-2.5 py-1 text-xs w-52"
              />
            </div>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-1.5 max-h-48 overflow-y-auto pr-1">
              {matchingConfirmed.map((cg) => {
                const cancelled = statusUpdates[cg.guest_id] === "declined";
                return (
                  <label
                    key={cg.guest_id}
                    className={`flex items-center gap-2 rounded-lg border px-2.5 py-1.5 cursor-pointer ${
                      cancelled
                        ? "bg-rose-50 border-rose-300 text-rose-900"
                        : "bg-[#FCF9F2] border-stone-200"
                    }`}
                  >
                    <input
                      type="checkbox"
                      checked={cancelled}
                      onChange={(e) => {
                        const next = { ...statusUpdates };
                        if (e.target.checked) next[cg.guest_id] = "declined";
                        else delete next[cg.guest_id];
                        setStatusUpdates(next);
                      }}
                    />
                    <span className="truncate font-medium">{cg.name}</span>
                    <span className="ml-auto text-[10px] text-stone-500 shrink-0 truncate max-w-[110px]">
                      {cg.group ?? cg.guest_id}
                    </span>
                  </label>
                );
              })}
            </div>
          </div>
        </div>

        {/* Footer */}
        <div className="bg-[#F3E9D6] border-t border-amber-900/15 px-5 py-3 flex items-center justify-between gap-3 text-xs">
          <div className="text-stone-700">
            Queued changes: <strong>+{pendingSelectedCount + newGuests.length}</strong> confirmed,{" "}
            <strong>{cancelledCount}</strong> declined
          </div>
          <div className="flex items-center gap-2">
            <button
              type="button"
              onClick={onClose}
              className="rounded-lg border border-stone-300 bg-white px-3.5 py-1.5 font-semibold text-stone-700 hover:bg-stone-50"
            >
              Cancel
            </button>
            <button
              type="button"
              disabled={isBusy || (pendingSelectedCount + newGuests.length + cancelledCount === 0)}
              onClick={handleSubmit}
              className="inline-flex items-center gap-1.5 rounded-lg bg-[#4A1221] hover:bg-[#61182C] text-amber-100 px-4 py-1.5 font-semibold disabled:opacity-50"
            >
              <Sparkles className="w-3.5 h-3.5 text-amber-300" />
              {isBusy ? "Re-optimising..." : "Generate Proposal"}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};
