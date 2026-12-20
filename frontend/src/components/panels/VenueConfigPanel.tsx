import React, { useState } from "react";
import { DoorOpen, Move, Plus, Trash2, Wind } from "lucide-react";
import type { Opening, OpeningKind, TableConfig, VenueConfig, WallSide } from "../../types/wedding";
import { findOpenTablePosition } from "../../utils/venueLayout";

interface VenueConfigPanelProps {
  venue: VenueConfig;
  tableDragEnabled: boolean;
  onToggleTableDrag: () => void;
  onUpdateVenue: (venue: VenueConfig) => void;
  onAddTable: (table: TableConfig) => void;
  onAddOpening: (opening: Opening) => void;
  onDeleteOpening: (openingId: string) => void;
}

export const VenueConfigPanel: React.FC<VenueConfigPanelProps> = ({
  venue,
  tableDragEnabled,
  onToggleTableDrag,
  onUpdateVenue,
  onAddTable,
  onAddOpening,
  onDeleteOpening,
}) => {
  const [newOpLabel, setNewOpLabel] = useState("West Window");
  const [newOpKind, setNewOpKind] = useState<OpeningKind>("window");
  const [newOpWall, setNewOpWall] = useState<WallSide>("west");
  const [newOpOffset, setNewOpOffset] = useState(4);
  const [newOpLength, setNewOpLength] = useState(3.5);

  const handleAddTable = () => {
    const maxNum = venue.tables.reduce((m, t) => Math.max(m, t.table_number), 0);
    const nextNum = maxNum + 1;
    const pos = findOpenTablePosition(venue);
    onAddTable({
      table_id: `T-${String(nextNum).padStart(2, "0")}-${Date.now().toString().slice(-3)}`,
      table_number: nextNum,
      x: pos.x,
      y: pos.y,
      capacity: 7,
      accessible_seats: 0,
      env_override: null,
    });
  };

  const handleAddOpening = (e: React.FormEvent) => {
    e.preventDefault();
    onAddOpening({
      opening_id: `OP-${Date.now().toString().slice(-5)}`,
      label: newOpLabel.trim() || `${newOpWall} ${newOpKind}`,
      kind: newOpKind,
      wall: newOpWall,
      offset: Math.max(0, newOpOffset),
      length: Math.max(0.5, newOpLength),
    });
  };

  return (
    <div className="space-y-4">
      {/* Interactive Table Drag & Drop Mode Toggle */}
      <div className="rounded-xl border border-sky-700/25 bg-gradient-to-br from-sky-50 to-white p-3.5 shadow-sm space-y-2">
        <div className="flex items-center justify-between gap-2">
          <div>
            <h2 className="font-display text-lg font-bold text-[#3D0F1C]">
              Reposition Tables
            </h2>
            <p className="text-[11px] text-stone-600">
              {tableDragEnabled
                ? "Drag any table on the floor plan to move it & recompute temperatures."
                : "Enable drag & drop to move round tables anywhere inside the hall."}
            </p>
          </div>
        </div>
        <button
          type="button"
          onClick={onToggleTableDrag}
          className={`w-full inline-flex items-center justify-center gap-2 rounded-lg px-3.5 py-2 text-xs font-bold shadow-sm transition ${
            tableDragEnabled
              ? "bg-sky-700 hover:bg-sky-800 text-white ring-2 ring-sky-300"
              : "bg-white hover:bg-sky-50 text-sky-900 border border-sky-300"
          }`}
        >
          <Move className="w-3.5 h-3.5" />
          {tableDragEnabled ? "Table Drag & Drop: ON (Click to Lock)" : "Enable Table Drag & Drop"}
        </button>
      </div>

      {/* Dimensions & Proximity Thresholds */}
      <div className="rounded-xl border border-amber-900/15 bg-white p-3.5 shadow-sm space-y-3">
        <div>
          <h2 className="font-display text-xl font-bold text-[#3D0F1C]">
            Hall &amp; 2D Thermal Diffusion Model
          </h2>
          <p className="text-[11px] text-stone-500">
            Steady-state 2D heat diffusion cooled by windows/entrances and warmed by hearths.
          </p>
        </div>

        <div className="grid grid-cols-2 gap-2 text-xs">
          <label className="block">
            <span className="text-[11px] font-medium text-stone-600">Hall Width (units)</span>
            <input
              type="number"
              min={12}
              max={90}
              step={1}
              value={venue.width}
              onChange={(e) =>
                onUpdateVenue({
                  ...venue,
                  width: Math.max(12, Math.min(90, Number(e.target.value) || 56)),
                })
              }
              className="mt-0.5 w-full rounded border border-stone-300 px-2 py-1 text-xs"
            />
          </label>
          <label className="block">
            <span className="text-[11px] font-medium text-stone-600">Hall Depth (units)</span>
            <input
              type="number"
              min={10}
              max={70}
              step={1}
              value={venue.height}
              onChange={(e) =>
                onUpdateVenue({
                  ...venue,
                  height: Math.max(10, Math.min(70, Number(e.target.value) || 44)),
                })
              }
              className="mt-0.5 w-full rounded border border-stone-300 px-2 py-1 text-xs"
            />
          </label>
        </div>

        <div className="pt-2 border-t border-stone-200 space-y-2 text-xs">
          <div className="flex items-center gap-1.5 font-semibold text-stone-700">
            <Wind className="w-3.5 h-3.5 text-sky-600" />
            Infiltration Scale &amp; Temperature Bounds
          </div>
          <div className="grid grid-cols-2 gap-2">
            <label className="block">
              <span className="text-[11px] text-stone-600">Draught Scale (&lt;=)</span>
              <input
                type="number"
                min={0}
                max={15}
                step={0.5}
                value={venue.thresholds.draught_distance}
                onChange={(e) => {
                  const d = Math.max(0, Number(e.target.value) || 0);
                  onUpdateVenue({
                    ...venue,
                    thresholds: {
                      ...venue.thresholds,
                      draught_distance: d,
                    },
                  });
                }}
                className="mt-0.5 w-full rounded border border-stone-300 px-2 py-1 text-xs"
              />
            </label>
            <label className="block">
              <span className="text-[11px] text-stone-600">Draught Cutoff (°C)</span>
              <input
                type="number"
                min={5}
                max={26}
                step={0.2}
                value={venue.thresholds.draught_temp_c ?? 19.2}
                onChange={(e) => {
                  const cut = Number(e.target.value);
                  onUpdateVenue({
                    ...venue,
                    thresholds: {
                      ...venue.thresholds,
                      draught_temp_c: Number.isFinite(cut) ? cut : 19.2,
                    },
                  });
                }}
                className="mt-0.5 w-full rounded border border-stone-300 px-2 py-1 text-xs"
              />
            </label>
            <label className="block">
              <span className="text-[11px] text-stone-600">Winter Exterior (°C)</span>
              <input
                type="number"
                min={-15}
                max={18}
                step={0.5}
                value={venue.thresholds.exterior_temp_c ?? 4}
                onChange={(e) => {
                  const ext = Number(e.target.value);
                  onUpdateVenue({
                    ...venue,
                    thresholds: {
                      ...venue.thresholds,
                      exterior_temp_c: Number.isFinite(ext) ? ext : 4,
                    },
                  });
                }}
                className="mt-0.5 w-full rounded border border-stone-300 px-2 py-1 text-xs"
              />
            </label>
            <label className="block">
              <span className="text-[11px] text-stone-600">Indoor Target (°C)</span>
              <input
                type="number"
                min={16}
                max={30}
                step={0.5}
                value={venue.thresholds.indoor_target_c ?? 22.5}
                onChange={(e) => {
                  const ind = Number(e.target.value);
                  onUpdateVenue({
                    ...venue,
                    thresholds: {
                      ...venue.thresholds,
                      indoor_target_c: Number.isFinite(ind) ? ind : 22.5,
                    },
                  });
                }}
                className="mt-0.5 w-full rounded border border-stone-300 px-2 py-1 text-xs"
              />
            </label>
          </div>
          <p className="text-[11px] text-stone-500">
            Draught &le; {venue.thresholds.draught_temp_c}°C, above is <strong>Warm</strong>;
            continuous °C drives CP-SAT thermal comfort.
          </p>
        </div>

        <button
          type="button"
          onClick={handleAddTable}
          className="w-full inline-flex items-center justify-center gap-1.5 rounded-lg bg-[#4A1221] hover:bg-[#61182C] text-amber-100 py-2 text-xs font-semibold transition"
        >
          <Plus className="w-3.5 h-3.5" />
          Add Round Table ({venue.tables.length + 1})
        </button>
      </div>

      {/* Windows & Entrances */}
      <div className="rounded-xl border border-amber-900/15 bg-white p-3.5 shadow-sm space-y-3">
        <div className="flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider text-stone-700">
          <DoorOpen className="w-3.5 h-3.5 text-amber-700" />
          Windows & Entrances ({venue.openings.length})
        </div>

        <ul className="space-y-1.5 max-h-44 overflow-y-auto pr-1">
          {venue.openings.map((op) => (
            <li
              key={op.opening_id}
              className="flex items-center justify-between gap-2 rounded-lg border border-stone-200 bg-[#FCF9F2] px-2.5 py-1.5 text-xs"
            >
              <div className="min-w-0">
                <div className="font-semibold text-stone-800 truncate">{op.label}</div>
                <div className="text-[10px] text-stone-500 capitalize">
                  {op.kind} · {op.wall} wall · offset {op.offset}, len {op.length}
                </div>
              </div>
              <button
                type="button"
                onClick={() => onDeleteOpening(op.opening_id)}
                className="p-1 text-stone-400 hover:text-red-700"
                title="Remove opening"
              >
                <Trash2 className="w-3.5 h-3.5" />
              </button>
            </li>
          ))}
        </ul>

        <form onSubmit={handleAddOpening} className="pt-2 border-t border-stone-200 space-y-2 text-xs">
          <div className="text-[11px] font-semibold text-stone-700">Add Perimeter Opening</div>
          <input
            type="text"
            value={newOpLabel}
            onChange={(e) => setNewOpLabel(e.target.value)}
            placeholder="Label (e.g. Side Door)"
            className="w-full rounded border border-stone-300 px-2 py-1 text-xs"
          />
          <div className="grid grid-cols-2 gap-1.5">
            <select
              value={newOpKind}
              onChange={(e) => setNewOpKind(e.target.value as OpeningKind)}
              className="rounded border border-stone-300 bg-white px-2 py-1 text-xs"
            >
              <option value="window">Window</option>
              <option value="entrance">Entrance / Exit</option>
            </select>
            <select
              value={newOpWall}
              onChange={(e) => setNewOpWall(e.target.value as WallSide)}
              className="rounded border border-stone-300 bg-white px-2 py-1 text-xs"
            >
              <option value="north">North Wall</option>
              <option value="south">South Wall</option>
              <option value="west">West Wall</option>
              <option value="east">East Wall</option>
            </select>
          </div>
          <div className="grid grid-cols-2 gap-1.5">
            <label className="block">
              <span className="text-[10px] text-stone-500">Offset (units)</span>
              <input
                type="number"
                min={0}
                step={0.5}
                value={newOpOffset}
                onChange={(e) => setNewOpOffset(Number(e.target.value) || 0)}
                className="w-full rounded border border-stone-300 px-2 py-1 text-xs"
              />
            </label>
            <label className="block">
              <span className="text-[10px] text-stone-500">Length (units)</span>
              <input
                type="number"
                min={0.5}
                step={0.5}
                value={newOpLength}
                onChange={(e) => setNewOpLength(Number(e.target.value) || 1)}
                className="w-full rounded border border-stone-300 px-2 py-1 text-xs"
              />
            </label>
          </div>
          <button
            type="submit"
            className="w-full rounded-lg border border-amber-800/30 bg-amber-50 hover:bg-amber-100 text-[#4A1221] py-1.5 text-xs font-semibold transition"
          >
            + Add Opening
          </button>
        </form>
      </div>
    </div>
  );
};
