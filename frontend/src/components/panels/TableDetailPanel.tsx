import React, { useState } from "react";
import { ArrowRightLeft, Flame, Trash2, Wind } from "lucide-react";
import type { ClassifiedTable, EnvZone, Guest, TableConfig } from "../../types/wedding";
import { envLabel, guestGroupColor, initials } from "../../utils/formatters";
import { WheelchairIcon } from "../common/Icons";

interface TableDetailPanelProps {
  table: ClassifiedTable;
  allTables: ClassifiedTable[];
  guestsAtTable: Guest[];
  venueEditMode: boolean;
  onSelectGuest: (guestId: string) => void;
  onManualMoveGuest: (guestId: string, targetTableId: string) => void;
  onUpdateTable: (table: TableConfig) => void;
  onDeleteTable: (tableId: string) => void;
}

export const TableDetailPanel: React.FC<TableDetailPanelProps> = ({
  table,
  allTables,
  guestsAtTable,
  venueEditMode,
  onSelectGuest,
  onManualMoveGuest,
  onUpdateTable,
  onDeleteTable,
}) => {
  const [movingGuestId, setMovingGuestId] = useState<string | null>(null);
  const [targetTableId, setTargetTableId] = useState<string>("");

  const wcUsed = guestsAtTable.filter((g) => g.wheelchair_required).length;
  const seatsUsed = guestsAtTable.reduce((acc, g) => acc + (g.wheelchair_required ? 2 : 1), 0);
  const draughtViolations =
    table.effective_env === "draught"
      ? guestsAtTable.filter((g) => g.draught_free_required)
      : [];

  const envBadge = {
    draught: {
      cls: "bg-slate-100 text-slate-800 border-slate-300",
      icon: <Wind className="w-3.5 h-3.5 text-slate-600" />,
    },
    warm: {
      cls: "bg-amber-100 text-amber-900 border-amber-300",
      icon: <Flame className="w-3.5 h-3.5 text-amber-600" />,
    },
  }[table.effective_env];

  const handleOverride = (override: EnvZone | null) => {
    onUpdateTable({
      table_id: table.table_id,
      table_number: table.table_number,
      name: table.name ?? null,
      x: table.x,
      y: table.y,
      capacity: table.capacity,
      accessible_seats: table.accessible_seats,
      env_override: override,
    });
  };

  return (
    <div className="space-y-4">
      {/* Header */}
      <div className="rounded-xl border border-amber-900/15 bg-white p-3.5 shadow-sm">
        <div className="flex items-start justify-between gap-2">
          <div>
            <div className="text-[11px] font-semibold uppercase tracking-wider text-amber-800">
              Round Table {table.table_number}
            </div>
            <h2 className="font-display text-2xl font-bold text-[#3D0F1C]">
              {table.name ? table.name : `Table ${table.table_number}`}
            </h2>
          </div>
          <span
            className={`inline-flex items-center gap-1 rounded-full border px-2.5 py-1 text-xs font-semibold tabular-nums ${envBadge.cls}`}
          >
            {envBadge.icon}
            {(table.effective_temp_c ?? 21.5).toFixed(1)}°C · {envLabel(table.effective_env)}
            {table.env_override ? " (Manual)" : ""}
          </span>
        </div>

        <div className="mt-3 grid grid-cols-2 gap-2 text-xs">
          <div className="rounded-lg bg-[#FAF5EB] px-2.5 py-2 border border-amber-900/10">
            <div className="text-stone-500">Seat Units Used</div>
            <div
              className={`font-bold text-sm tabular-nums ${
                seatsUsed > table.capacity ? "text-red-700" : "text-stone-900"
              }`}
            >
              {seatsUsed} / {table.capacity} seats
            </div>
            <div className="text-[10px] text-stone-500 tabular-nums">
              {guestsAtTable.length} guest{guestsAtTable.length === 1 ? "" : "s"}
              {wcUsed > 0 ? ` (${wcUsed} WC = ${wcUsed * 2} seats)` : ""}
            </div>
          </div>
          <div className="rounded-lg bg-[#FAF5EB] px-2.5 py-2 border border-amber-900/10">
            <div className="text-stone-500">Wheelchair Bays</div>
            <div
              className={`font-bold text-sm tabular-nums ${
                wcUsed > table.accessible_seats ? "text-red-700" : "text-teal-800"
              }`}
            >
              {wcUsed} / {table.accessible_seats} accessible
            </div>
            <div className="text-[10px] text-stone-500">Each wheelchair uses 2 seats</div>
          </div>
        </div>

        {/* Physics & proximity explanation */}
        <div className="mt-2.5 text-[11px] text-stone-600 leading-relaxed space-y-0.5">
          <div>
            2D Thermal Field: <strong className="tabular-nums">{(table.temperature_c ?? 21.5).toFixed(2)}°C</strong>
            {" · "}Comfort index <strong className="tabular-nums">{(table.thermal_comfort ?? 0.9).toFixed(2)}</strong>
          </div>
          {table.nearest_opening_distance !== null && table.nearest_opening_distance !== undefined ? (
            <div>
              Nearest opening: <strong>{table.nearest_opening_label}</strong> (
              <span className="tabular-nums">{table.nearest_opening_distance}</span> units) →
              auto <strong>{envLabel(table.auto_env)}</strong>.
            </div>
          ) : (
            <div>No perimeter openings nearby → auto-classified as Warm.</div>
          )}
        </div>

        {/* Manual Environment Override */}
        <div className="mt-3 pt-2.5 border-t border-stone-200">
          <div className="text-[11px] font-semibold text-stone-700 mb-1.5">
            Environmental Classification Override
          </div>
          <div className="grid grid-cols-3 gap-1 text-[11px]">
            {(
              [
                { val: null, label: `Auto (${envLabel(table.auto_env)})` },
                { val: "warm", label: "Warm" },
                { val: "draught", label: "Draught" },
              ] as Array<{ val: EnvZone | null; label: string }>
            ).map((opt) => {
              const active = (table.env_override ?? null) === opt.val;
              return (
                <button
                  key={opt.label}
                  type="button"
                  onClick={() => handleOverride(opt.val)}
                  className={`rounded-md py-1 px-1.5 font-medium border transition truncate ${
                    active
                      ? "bg-[#4A1221] text-amber-100 border-[#4A1221]"
                      : "bg-stone-50 text-stone-700 border-stone-200 hover:bg-stone-100"
                  }`}
                >
                  {opt.label}
                </button>
              );
            })}
          </div>
        </div>

        {/* Capacity & Accessibility controls */}
        <div className="mt-3 pt-2.5 border-t border-stone-200 grid grid-cols-2 gap-2 text-xs">
          <label className="block">
            <span className="text-[11px] font-medium text-stone-600">Table Capacity</span>
            <input
              type="number"
              min={1}
              max={40}
              value={table.capacity}
              onChange={(e) => {
                const cap = Math.max(1, Math.min(40, Number(e.target.value) || 1));
                onUpdateTable({
                  ...table,
                  capacity: cap,
                  accessible_seats: Math.min(table.accessible_seats, cap),
                });
              }}
              className="mt-0.5 w-full rounded-md border border-stone-300 px-2 py-1 text-xs bg-white"
            />
          </label>
          <label className="block">
            <span className="text-[11px] font-medium text-stone-600">Wheelchair Seats</span>
            <input
              type="number"
              min={0}
              max={table.capacity}
              value={table.accessible_seats}
              onChange={(e) => {
                const acc = Math.max(0, Math.min(table.capacity, Number(e.target.value) || 0));
                onUpdateTable({ ...table, accessible_seats: acc });
              }}
              className="mt-0.5 w-full rounded-md border border-stone-300 px-2 py-1 text-xs bg-white"
            />
          </label>
        </div>

        {venueEditMode && (
          <div className="mt-2.5 flex items-center justify-between gap-2 pt-2 border-t border-stone-200 text-[11px]">
            <span className="text-stone-500 tabular-nums">
              Pos: ({table.x.toFixed(1)}, {table.y.toFixed(1)})
            </span>
            <button
              type="button"
              onClick={() => onDeleteTable(table.table_id)}
              className="inline-flex items-center gap-1 rounded-md border border-red-200 bg-red-50 px-2 py-1 text-red-700 hover:bg-red-100 font-medium"
            >
              <Trash2 className="w-3 h-3" />
              Remove Table
            </button>
          </div>
        )}
      </div>

      {draughtViolations.length > 0 && (
        <div className="rounded-xl border border-red-300 bg-red-50 p-3 text-xs text-red-800">
          <strong>Draught Conflict:</strong>{" "}
          {draughtViolations.map((g) => g.name).join(", ")} require draught-free seating.
        </div>
      )}

      {/* Seated Guests List */}
      <div className="rounded-xl border border-amber-900/15 bg-white p-3.5 shadow-sm">
        <div className="flex items-center justify-between mb-2.5">
          <h3 className="text-xs font-bold uppercase tracking-wider text-stone-700">
            Assigned Guests ({guestsAtTable.length})
          </h3>
          <span className="text-[11px] text-stone-500">Drag guest or use Move</span>
        </div>

        {guestsAtTable.length === 0 ? (
          <p className="text-xs text-stone-500 py-3 text-center">
            No guests currently assigned to Table {table.table_number}.
          </p>
        ) : (
          <ul className="space-y-1.5">
            {guestsAtTable.map((g) => (
              <li
                key={g.guest_id}
                draggable={!venueEditMode}
                onDragStart={(e) => {
                  e.dataTransfer.setData("text/guest-id", g.guest_id);
                  e.dataTransfer.setData("text/from-table", table.table_id);
                  e.dataTransfer.effectAllowed = "move";
                }}
                className="rounded-lg border border-stone-200 bg-[#FCF9F2] p-2 hover:border-amber-400 transition cursor-grab active:cursor-grabbing"
              >
                <div className="flex items-center justify-between gap-2">
                  <button
                    type="button"
                    onClick={() => onSelectGuest(g.guest_id)}
                    className="flex items-center gap-2 text-left min-w-0 flex-1"
                  >
                    <span
                      className="w-6 h-6 rounded-full flex items-center justify-center text-[10px] font-bold text-white shrink-0"
                      style={{ backgroundColor: guestGroupColor(g) }}
                    >
                      {initials(g.name)}
                    </span>
                    <div className="min-w-0">
                      <div className="text-xs font-semibold text-stone-900 truncate">{g.name}</div>
                      <div className="text-[10px] text-stone-500 truncate">
                        {g.guest_id}
                        {g.group ? ` · ${g.group}` : ""}
                      </div>
                    </div>
                  </button>

                  <div className="flex items-center gap-1 shrink-0">
                    {g.wheelchair_required && (
                      <span
                        title="Wheelchair accessible seat required"
                        className="p-1 rounded bg-teal-100 text-teal-800"
                      >
                        <WheelchairIcon className="w-3 h-3" />
                      </span>
                    )}
                    {g.draught_free_required && (
                      <span
                        title="Draught-free required"
                        className="p-1 rounded bg-sky-100 text-sky-800"
                      >
                        <Wind className="w-3 h-3" />
                      </span>
                    )}
                    <button
                      type="button"
                      onClick={() => {
                        if (movingGuestId === g.guest_id) {
                          setMovingGuestId(null);
                        } else {
                          setMovingGuestId(g.guest_id);
                          const firstOther = allTables.find((t) => t.table_id !== table.table_id);
                          setTargetTableId(firstOther?.table_id ?? "");
                        }
                      }}
                      className="p-1 rounded border border-stone-300 bg-white hover:bg-amber-50 text-stone-700"
                      title="Move guest to another table"
                    >
                      <ArrowRightLeft className="w-3 h-3" />
                    </button>
                  </div>
                </div>

                {movingGuestId === g.guest_id && (
                  <div className="mt-2 pt-2 border-t border-stone-200 flex items-center gap-1.5">
                    <select
                      value={targetTableId}
                      onChange={(e) => setTargetTableId(e.target.value)}
                      className="flex-1 rounded border border-stone-300 bg-white px-2 py-1 text-xs"
                    >
                      {allTables
                        .filter((t) => t.table_id !== table.table_id)
                        .map((t) => (
                          <option key={t.table_id} value={t.table_id}>
                            Table {t.table_number} ({envLabel(t.effective_env)}, cap {t.capacity})
                          </option>
                        ))}
                    </select>
                    <button
                      type="button"
                      onClick={() => {
                        if (targetTableId) {
                          onManualMoveGuest(g.guest_id, targetTableId);
                          setMovingGuestId(null);
                        }
                      }}
                      className="rounded bg-[#4A1221] text-amber-100 px-2.5 py-1 text-xs font-semibold hover:bg-[#61182C]"
                    >
                      Move
                    </button>
                  </div>
                )}
              </li>
            ))}
          </ul>
        )}
      </div>
    </div>
  );
};
