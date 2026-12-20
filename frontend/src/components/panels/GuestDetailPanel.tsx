import React, { useEffect, useState } from "react";
import { ArrowRightLeft, MapPin, Save, ShieldAlert, Wind } from "lucide-react";
import type {
  ClassifiedTable,
  Guest,
  PreferenceStrength,
  RsvpStatus,
} from "../../types/wedding";
import { envLabel, guestGroupColor, initials } from "../../utils/formatters";
import { WheelchairIcon } from "../common/Icons";

interface GuestDetailPanelProps {
  guest: Guest;
  allGuests: Guest[];
  classifiedTables: ClassifiedTable[];
  assignedTableId?: string;
  onSelectTable: (tableId: string) => void;
  onSaveGuest: (updated: Guest) => void;
  onManualMoveGuest: (guestId: string, targetTableId: string) => void;
}

export const GuestDetailPanel: React.FC<GuestDetailPanelProps> = ({
  guest,
  allGuests,
  classifiedTables,
  assignedTableId,
  onSelectTable,
  onSaveGuest,
  onManualMoveGuest,
}) => {
  const [draft, setDraft] = useState<Guest>(guest);
  const [moveTargetId, setMoveTargetId] = useState<string>(assignedTableId ?? "");

  useEffect(() => {
    setDraft(guest);
    setMoveTargetId(assignedTableId ?? classifiedTables[0]?.table_id ?? "");
  }, [guest, assignedTableId, classifiedTables]);

  const guestNameById = new Map(allGuests.map((g) => [g.guest_id, g.name]));
  const assignedTable = classifiedTables.find((t) => t.table_id === assignedTableId);

  return (
    <div className="space-y-4">
      <div className="rounded-xl border border-amber-900/15 bg-white p-3.5 shadow-sm">
        <div className="flex items-start gap-3">
          <div
            className="w-10 h-10 rounded-full flex items-center justify-center text-sm font-bold text-white shrink-0"
            style={{ backgroundColor: guestGroupColor(guest) }}
          >
            {initials(guest.name)}
          </div>
          <div className="min-w-0 flex-1">
            <div className="text-[11px] font-semibold uppercase tracking-wider text-stone-500">
              {guest.guest_id}
              {guest.role_note ? ` · ${guest.role_note}` : ""}
            </div>
            <h2 className="font-display text-2xl font-bold text-[#3D0F1C] truncate">
              {guest.name}
            </h2>
          </div>
        </div>

        {/* Current Table & Manual Reassignment */}
        <div className="mt-3 rounded-lg bg-[#FAF5EB] border border-amber-900/10 p-2.5 text-xs">
          <div className="flex items-center justify-between">
            <span className="text-stone-600 font-medium">Current Seating</span>
            {assignedTable ? (
              <button
                type="button"
                onClick={() => onSelectTable(assignedTable.table_id)}
                className="inline-flex items-center gap-1 font-bold text-[#4A1221] hover:underline"
              >
                <MapPin className="w-3.5 h-3.5" />
                Table {assignedTable.table_number} ({envLabel(assignedTable.effective_env)})
              </button>
            ) : (
              <span className="text-stone-500">Unassigned</span>
            )}
          </div>

          {guest.rsvp_status === "confirmed" && classifiedTables.length > 0 && (
            <div className="mt-2 flex items-center gap-1.5">
              <select
                value={moveTargetId}
                onChange={(e) => setMoveTargetId(e.target.value)}
                className="flex-1 rounded border border-stone-300 bg-white px-2 py-1 text-xs"
              >
                {classifiedTables.map((t) => (
                  <option key={t.table_id} value={t.table_id}>
                    Table {t.table_number} ({envLabel(t.effective_env)}, cap {t.capacity})
                  </option>
                ))}
              </select>
              <button
                type="button"
                disabled={!moveTargetId || moveTargetId === assignedTableId}
                onClick={() => {
                  if (moveTargetId) onManualMoveGuest(guest.guest_id, moveTargetId);
                }}
                className="inline-flex items-center gap-1 rounded bg-[#4A1221] text-amber-100 px-2.5 py-1 text-xs font-semibold hover:bg-[#61182C] disabled:opacity-45"
              >
                <ArrowRightLeft className="w-3 h-3" />
                Move
              </button>
            </div>
          )}
        </div>

        {/* Editable Guest Preferences & Constraints */}
        <div className="mt-3 space-y-2.5 text-xs">
          <div className="grid grid-cols-2 gap-2">
            <label className="block">
              <span className="text-[11px] font-medium text-stone-600">RSVP Status</span>
              <select
                value={draft.rsvp_status}
                onChange={(e) => setDraft({ ...draft, rsvp_status: e.target.value as RsvpStatus })}
                className="mt-0.5 w-full rounded border border-stone-300 bg-white px-2 py-1.5 text-xs"
              >
                <option value="confirmed">Confirmed</option>
                <option value="pending">Pending</option>
                <option value="declined">Declined</option>
              </select>
            </label>

            <label className="block">
              <span className="text-[11px] font-medium text-stone-600">Role / Note</span>
              <input
                type="text"
                value={draft.role_note ?? ""}
                onChange={(e) =>
                  setDraft({ ...draft, role_note: e.target.value || null })
                }
                placeholder="Optional note"
                className="mt-0.5 w-full rounded border border-stone-300 px-2 py-1 text-xs"
              />
            </label>
          </div>

          <label className="block">
            <span className="text-[11px] font-medium text-stone-600">Email</span>
            <input
              type="email"
              value={draft.email ?? ""}
              onChange={(e) =>
                setDraft({ ...draft, email: e.target.value || null })
              }
              placeholder="guest@example.com"
              className="mt-0.5 w-full rounded border border-stone-300 px-2 py-1 text-xs"
            />
          </label>

          <div className="grid grid-cols-2 gap-2">
            <label className="block">
              <span className="text-[11px] font-medium text-stone-600">Group</span>
              <input
                type="text"
                value={draft.group ?? ""}
                onChange={(e) =>
                  setDraft({ ...draft, group: e.target.value || null })
                }
                placeholder="e.g. Sharma Family"
                className="mt-0.5 w-full rounded border border-stone-300 px-2 py-1 text-xs"
              />
            </label>
            <label className="block">
              <span className="text-[11px] font-medium text-stone-600">Group Priority</span>
              <select
                value={draft.group_priority}
                onChange={(e) =>
                  setDraft({ ...draft, group_priority: e.target.value as PreferenceStrength })
                }
                className="mt-0.5 w-full rounded border border-stone-300 bg-white px-2 py-1 text-xs"
              >
                <option value="none">None</option>
                <option value="normal">Normal</option>
                <option value="strong">Strong</option>
              </select>
            </label>
          </div>

          {/* Hard Requirements */}
          <div className="pt-2 border-t border-stone-200 space-y-1.5">
            <div className="text-[11px] font-bold uppercase tracking-wider text-stone-700">
              Hard Seating Requirements
            </div>
            <label className="flex items-center gap-2 cursor-pointer">
              <input
                type="checkbox"
                checked={draft.wheelchair_required}
                onChange={(e) =>
                  setDraft({ ...draft, wheelchair_required: e.target.checked })
                }
                className="rounded border-stone-300"
              />
              <WheelchairIcon className="w-3.5 h-3.5 text-teal-700" />
              <span>Wheelchair-accessible seat required (uses 2 seats)</span>
            </label>
            <label className="flex items-center gap-2 cursor-pointer">
              <input
                type="checkbox"
                checked={draft.draught_free_required}
                onChange={(e) =>
                  setDraft({ ...draft, draught_free_required: e.target.checked })
                }
                className="rounded border-stone-300"
              />
              <Wind className="w-3.5 h-3.5 text-sky-700" />
              <span>Draught-free table required (Warm only)</span>
            </label>
          </div>

          {/* Separation rules */}
          <div className="pt-2 border-t border-stone-200 space-y-2">
            <div>
              <div className="text-[11px] font-semibold text-stone-700 flex items-center gap-1">
                <ShieldAlert className="w-3 h-3 text-red-700" />
                Must Not Sit With (Comma-separated IDs)
              </div>
              <input
                type="text"
                value={draft.must_not_sit_with.join(", ")}
                onChange={(e) => {
                  const ids = Array.from(
                    new Set(
                      e.target.value
                        .split(",")
                        .map((s) => s.trim())
                        .filter((id) => id.length > 0 && id !== guest.guest_id)
                    )
                  );
                  setDraft({ ...draft, must_not_sit_with: ids });
                }}
                placeholder="e.g. G-005, G-010"
                className="mt-1 w-full rounded border border-stone-300 bg-white px-2 py-1 text-[11px]"
              />
              <div className="mt-1 flex flex-wrap gap-1">
                {draft.must_not_sit_with.length === 0 ? (
                  <span className="text-[11px] text-stone-400">None</span>
                ) : (
                  draft.must_not_sit_with.map((sid) => (
                    <span
                      key={sid}
                      className="inline-flex items-center gap-1 rounded-full bg-red-50 border border-red-200 px-2 py-0.5 text-[11px] text-red-900"
                    >
                      {guestNameById.get(sid) ?? sid} ({sid})
                      <button
                        type="button"
                        onClick={() =>
                          setDraft({
                            ...draft,
                            must_not_sit_with: draft.must_not_sit_with.filter((x) => x !== sid),
                          })
                        }
                        className="text-red-700 font-bold"
                      >
                        ×
                      </button>
                    </span>
                  ))
                )}
              </div>
              <select
                value=""
                onChange={(e) => {
                  const id = e.target.value;
                  if (id && !draft.must_not_sit_with.includes(id)) {
                    setDraft({
                      ...draft,
                      must_not_sit_with: [...draft.must_not_sit_with, id],
                    });
                  }
                }}
                className="mt-1 w-full rounded border border-stone-300 bg-white px-2 py-1 text-[11px]"
              >
                <option value="">+ Add separation rule...</option>
                {allGuests
                  .filter(
                    (o) => o.guest_id !== guest.guest_id && !draft.must_not_sit_with.includes(o.guest_id)
                  )
                  .slice(0, 120)
                  .map((o) => (
                    <option key={o.guest_id} value={o.guest_id}>
                      {o.name} ({o.guest_id})
                    </option>
                  ))}
              </select>
            </div>
          </div>

          <button
            type="button"
            onClick={() => onSaveGuest(draft)}
            className="w-full mt-2 inline-flex items-center justify-center gap-1.5 rounded-lg bg-[#4A1221] hover:bg-[#61182C] text-amber-100 py-2 text-xs font-semibold transition"
          >
            <Save className="w-3.5 h-3.5" />
            Save Guest Requirements
          </button>
        </div>
      </div>
    </div>
  );
};
