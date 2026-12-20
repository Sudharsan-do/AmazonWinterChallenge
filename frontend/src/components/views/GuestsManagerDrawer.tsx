import React, { useMemo, useRef, useState } from "react";
import {
  AlertCircle,
  CheckCircle2,
  Download,
  FileSpreadsheet,
  MapPin,
  Plus,
  Search,
  Trash2,
  Upload,
  Wind,
  X,
} from "lucide-react";
import type {
  ClassifiedTable,
  CsvImportResponse,
  Guest,
  PreferenceStrength,
  RsvpStatus,
  SeatingPlan,
} from "../../types/wedding";
import { api } from "../../api/client";
import { guestGroupColor, initials } from "../../utils/formatters";
import { WheelchairIcon } from "../common/Icons";

interface GuestsManagerDrawerProps {
  guests: Guest[];
  classifiedTables: ClassifiedTable[];
  activePlan?: SeatingPlan | null;
  onClose: () => void;
  onLocateGuest: (guestId: string, tableId?: string) => void;
  onCreateGuest: (guest: Guest, autoSeat?: boolean) => Promise<void>;
  onUpdateGuest: (guest: Guest) => Promise<void>;
  onDeleteGuest: (guestId: string) => Promise<void>;
  onImportComplete: () => Promise<void>;
}

export const GuestsManagerDrawer: React.FC<GuestsManagerDrawerProps> = ({
  guests,
  classifiedTables,
  activePlan,
  onClose,
  onLocateGuest,
  onCreateGuest,
  onUpdateGuest,
  onDeleteGuest,
  onImportComplete,
}) => {
  const [search, setSearch] = useState("");
  const [rsvpFilter, setRsvpFilter] = useState<"all" | RsvpStatus>("all");
  const [importMode, setImportMode] = useState<"replace" | "merge">("merge");
  const [importResult, setImportResult] = useState<CsvImportResponse | null>(null);
  const [showAddForm, setShowAddForm] = useState(false);
  const [addError, setAddError] = useState<string | null>(null);
  const fileInputRef = useRef<HTMLInputElement | null>(null);

  const nextIdSuggestion = useMemo(() => {
    let maxN = guests.length;
    for (const g of guests) {
      const m = g.guest_id.match(/\d+/);
      if (m) maxN = Math.max(maxN, Number(m[0]));
    }
    return `G-${String(maxN + 1).padStart(3, "0")}`;
  }, [guests]);

  const [newGuest, setNewGuest] = useState<Guest>({
    guest_id: nextIdSuggestion,
    name: "",
    email: null,
    group: null,
    group_priority: "normal",
    rsvp_status: "confirmed",
    wheelchair_required: false,
    draught_free_required: false,
    must_not_sit_with: [],
    role_note: null,
  });
  const [sepIdsText, setSepIdsText] = useState("");

  const tableNumById = useMemo(
    () => new Map(classifiedTables.map((t) => [t.table_id, t.table_number])),
    [classifiedTables]
  );

  const filtered = useMemo(() => {
    const q = search.trim().toLowerCase();
    return guests.filter((g) => {
      if (rsvpFilter !== "all" && g.rsvp_status !== rsvpFilter) return false;
      if (!q) return true;
      return (
        g.name.toLowerCase().includes(q) ||
        g.guest_id.toLowerCase().includes(q) ||
        (g.email && g.email.toLowerCase().includes(q)) ||
        (g.group && g.group.toLowerCase().includes(q))
      );
    });
  }, [guests, search, rsvpFilter]);

  const handleFileUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    try {
      const resp = await api.importGuests(file, importMode);
      setImportResult(resp);
      if (resp.success) {
        await onImportComplete();
      }
    } catch (err) {
      setImportResult({
        success: false,
        imported_count: 0,
        updated_count: 0,
        errors: [
          {
            row_number: 1,
            message: err instanceof Error ? err.message : "Upload failed",
          },
        ],
        warnings: [],
      });
    } finally {
      if (fileInputRef.current) fileInputRef.current.value = "";
    }
  };

  const submitNewGuest = async (autoSeat: boolean) => {
    setAddError(null);
    if (!newGuest.name.trim()) {
      setAddError("Please enter the guest's full name.");
      return;
    }
    try {
      const parsedSep = Array.from(
        new Set(
          sepIdsText
            .split(",")
            .map((s) => s.trim())
            .filter(Boolean)
        )
      );
      await onCreateGuest(
        {
          ...newGuest,
          guest_id: newGuest.guest_id.trim() || nextIdSuggestion,
          name: newGuest.name.trim(),
          must_not_sit_with: parsedSep,
        },
        autoSeat
      );
      setShowAddForm(false);
      setSepIdsText("");
      setNewGuest({
        guest_id: `G-${String(guests.length + 2).padStart(3, "0")}`,
        name: "",
        email: null,
        group: null,
        group_priority: "normal",
        rsvp_status: "confirmed",
        wheelchair_required: false,
        draught_free_required: false,
        must_not_sit_with: [],
        role_note: null,
      });
    } catch (err) {
      setAddError(err instanceof Error ? err.message : "Failed to add guest");
    }
  };

  const handleCreateSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    await submitNewGuest(false);
  };

  return (
    <div className="absolute inset-0 z-20 bg-[#0A1424]/75 backdrop-blur-sm flex items-stretch justify-center p-4">
      <div className="w-full max-w-6xl bg-[#FAF5EB] rounded-2xl border border-amber-400/40 shadow-2xl flex flex-col overflow-hidden">
        {/* Header */}
        <div className="bg-[#3D0F1C] px-5 py-3.5 text-amber-50 flex flex-wrap items-center justify-between gap-3 border-b border-amber-400/30">
          <div>
            <h2 className="font-display text-2xl font-bold text-amber-100">
              Wedding Guest Roster ({guests.length})
            </h2>
            <p className="text-xs text-amber-200/80">
              Manage RSVPs, seating constraints, CSV/Excel imports, and groups.
            </p>
          </div>
          <div className="flex flex-wrap items-center gap-2">
            <a
              href="/api/guests/template.csv"
              download="shaadi_guests_template.csv"
              className="inline-flex items-center gap-1.5 rounded-lg border border-amber-300/35 bg-white/10 hover:bg-white/20 px-3 py-1.5 text-xs font-medium text-amber-100 transition"
            >
              <Download className="w-3.5 h-3.5" />
              CSV Template
            </a>
            <a
              href="/api/guests/export.csv"
              download="shaadi_guests_export.csv"
              className="inline-flex items-center gap-1.5 rounded-lg border border-amber-300/35 bg-white/10 hover:bg-white/20 px-3 py-1.5 text-xs font-medium text-amber-100 transition"
            >
              <FileSpreadsheet className="w-3.5 h-3.5" />
              Export CSV
            </a>
            <button
              type="button"
              onClick={() => {
                setNewGuest((prev) => ({ ...prev, guest_id: nextIdSuggestion }));
                setShowAddForm((v) => !v);
              }}
              className="inline-flex items-center gap-1.5 rounded-lg bg-amber-400 hover:bg-amber-300 text-[#2D0A14] px-3 py-1.5 text-xs font-bold transition"
            >
              <Plus className="w-3.5 h-3.5" />
              Add Guest
            </button>
            <button
              type="button"
              onClick={onClose}
              className="p-1.5 rounded-lg text-amber-200 hover:bg-white/10"
              aria-label="Close guest manager"
            >
              <X className="w-5 h-5" />
            </button>
          </div>
        </div>

        {/* Toolbar: Search, Filter, CSV/Excel Import */}
        <div className="px-5 py-3 bg-[#F3E9D6] border-b border-amber-900/15 flex flex-wrap items-center justify-between gap-3">
          <div className="flex flex-wrap items-center gap-2">
            <div className="relative">
              <Search className="w-3.5 h-3.5 text-stone-400 absolute left-2.5 top-1/2 -translate-y-1/2" />
              <input
                type="text"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="Search name, ID, family..."
                className="rounded-lg border border-stone-300 bg-white pl-8 pr-3 py-1.5 text-xs w-60 focus:outline-none focus:border-[#4A1221]"
              />
            </div>

            <div className="flex items-center gap-1 bg-white rounded-lg border border-stone-300 p-0.5 text-xs">
              {(["all", "confirmed", "pending", "declined"] as const).map((status) => (
                <button
                  key={status}
                  type="button"
                  onClick={() => setRsvpFilter(status)}
                  className={`px-2.5 py-1 rounded-md font-medium capitalize transition ${
                    rsvpFilter === status
                      ? "bg-[#4A1221] text-amber-100"
                      : "text-stone-600 hover:bg-stone-100"
                  }`}
                >
                  {status}
                </button>
              ))}
            </div>
          </div>

          <div className="flex items-center gap-2 text-xs">
            <select
              value={importMode}
              onChange={(e) => setImportMode(e.target.value as "replace" | "merge")}
              className="rounded-lg border border-stone-300 bg-white px-2.5 py-1.5 text-xs"
            >
              <option value="merge">Import Mode: Merge / Update</option>
              <option value="replace">Import Mode: Replace All</option>
            </select>
            <input
              ref={fileInputRef}
              type="file"
              accept=".csv,.xlsx,.xlsm"
              onChange={handleFileUpload}
              className="hidden"
            />
            <button
              type="button"
              onClick={() => fileInputRef.current?.click()}
              className="inline-flex items-center gap-1.5 rounded-lg border border-[#4A1221]/30 bg-white hover:bg-amber-50 px-3 py-1.5 font-semibold text-[#4A1221] transition"
            >
              <Upload className="w-3.5 h-3.5" />
              Import CSV / Excel
            </button>
          </div>
        </div>

        {/* Import Validation Banner */}
        {importResult && (
          <div
            className={`mx-5 mt-3 rounded-xl border p-3 text-xs ${
              importResult.success
                ? "border-emerald-300 bg-emerald-50 text-emerald-900"
                : "border-red-300 bg-red-50 text-red-900"
            }`}
          >
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2 font-bold">
                {importResult.success ? (
                  <>
                    <CheckCircle2 className="w-4 h-4 text-emerald-600" />
                    Import Successful: {importResult.imported_count} added,{" "}
                    {importResult.updated_count} updated.
                  </>
                ) : (
                  <>
                    <AlertCircle className="w-4 h-4 text-red-600" />
                    Import Rejected ({importResult.errors.length} validation error
                    {importResult.errors.length === 1 ? "" : "s"}). No existing data was overwritten.
                  </>
                )}
              </div>
              <button
                type="button"
                onClick={() => setImportResult(null)}
                className="font-semibold hover:underline"
              >
                Dismiss
              </button>
            </div>
            {importResult.errors.length > 0 && (
              <ul className="mt-2 max-h-32 overflow-y-auto space-y-1 text-[11px]">
                {importResult.errors.map((err, i) => (
                  <li key={i} className="rounded bg-white px-2 py-1 border border-red-200">
                    Row {err.row_number}
                    {err.column ? ` [${err.column}]` : ""}
                    {err.guest_id ? ` (${err.guest_id})` : ""}: {err.message}
                  </li>
                ))}
              </ul>
            )}
          </div>
        )}

        {/* Inline Manual Guest Creation Form */}
        {showAddForm && (
          <form
            onSubmit={handleCreateSubmit}
            className="mx-5 mt-3 rounded-xl border border-amber-900/20 bg-white p-4 shadow-sm space-y-3 text-xs"
          >
            <div className="flex items-center justify-between">
              <h3 className="font-bold text-sm text-[#3D0F1C]">Add New Guest Manually</h3>
              <button
                type="button"
                onClick={() => setShowAddForm(false)}
                className="text-stone-500 hover:text-stone-800"
              >
                Cancel
              </button>
            </div>
            {addError && (
              <div className="rounded bg-red-50 border border-red-300 px-3 py-1.5 text-red-800">
                {addError}
              </div>
            )}
            <div className="grid grid-cols-2 sm:grid-cols-4 gap-2.5">
              <label className="block">
                <span className="text-[11px] font-medium text-stone-600">Guest ID</span>
                <input
                  type="text"
                  required
                  value={newGuest.guest_id}
                  onChange={(e) => setNewGuest({ ...newGuest, guest_id: e.target.value })}
                  className="mt-0.5 w-full rounded border border-stone-300 px-2 py-1.5"
                />
              </label>
              <label className="block">
                <span className="text-[11px] font-medium text-stone-600">Full Name *</span>
                <input
                  type="text"
                  required
                  value={newGuest.name}
                  onChange={(e) => setNewGuest({ ...newGuest, name: e.target.value })}
                  placeholder="e.g. Devika Nair"
                  className="mt-0.5 w-full rounded border border-stone-300 px-2 py-1.5"
                />
              </label>
              <label className="block">
                <span className="text-[11px] font-medium text-stone-600">Email</span>
                <input
                  type="email"
                  value={newGuest.email ?? ""}
                  onChange={(e) =>
                    setNewGuest({ ...newGuest, email: e.target.value || null })
                  }
                  placeholder="devika@example.com"
                  className="mt-0.5 w-full rounded border border-stone-300 px-2 py-1.5"
                />
              </label>
              <label className="block">
                <span className="text-[11px] font-medium text-stone-600">Group</span>
                <input
                  type="text"
                  value={newGuest.group ?? ""}
                  onChange={(e) =>
                    setNewGuest({ ...newGuest, group: e.target.value || null })
                  }
                  placeholder="Optional"
                  className="mt-0.5 w-full rounded border border-stone-300 px-2 py-1.5"
                />
              </label>
              <label className="block">
                <span className="text-[11px] font-medium text-stone-600">Group Priority</span>
                <select
                  value={newGuest.group_priority}
                  onChange={(e) =>
                    setNewGuest({
                      ...newGuest,
                      group_priority: e.target.value as PreferenceStrength,
                    })
                  }
                  className="mt-0.5 w-full rounded border border-stone-300 bg-white px-2 py-1.5"
                >
                  <option value="none">None</option>
                  <option value="normal">Normal</option>
                  <option value="strong">Strong</option>
                </select>
              </label>
            </div>
            <div className="flex flex-wrap items-center gap-4">
              <label className="flex items-center gap-1.5">
                <span className="text-stone-600">RSVP:</span>
                <select
                  value={newGuest.rsvp_status}
                  onChange={(e) =>
                    setNewGuest({ ...newGuest, rsvp_status: e.target.value as RsvpStatus })
                  }
                  className="rounded border border-stone-300 bg-white px-2 py-1"
                >
                  <option value="confirmed">Confirmed</option>
                  <option value="pending">Pending</option>
                  <option value="declined">Declined</option>
                </select>
              </label>
              <label className="flex items-center gap-1.5">
                <span className="text-stone-600">Must Not Sit With:</span>
                <input
                  type="text"
                  value={sepIdsText}
                  onChange={(e) => setSepIdsText(e.target.value)}
                  placeholder="e.g. G-005, G-010"
                  className="rounded border border-stone-300 px-2 py-1 w-40"
                />
              </label>
              <label className="inline-flex items-center gap-1.5 cursor-pointer">
                <input
                  type="checkbox"
                  checked={newGuest.wheelchair_required}
                  onChange={(e) =>
                    setNewGuest({ ...newGuest, wheelchair_required: e.target.checked })
                  }
                />
                Wheelchair (2 seats)
              </label>
              <label className="inline-flex items-center gap-1.5 cursor-pointer">
                <input
                  type="checkbox"
                  checked={newGuest.draught_free_required}
                  onChange={(e) =>
                    setNewGuest({ ...newGuest, draught_free_required: e.target.checked })
                  }
                />
                Draught-Free
              </label>
              <div className="ml-auto flex items-center gap-2">
                <button
                  type="submit"
                  className="rounded-lg border border-stone-300 bg-white hover:bg-stone-50 text-stone-800 px-3.5 py-1.5 font-semibold"
                >
                  Save Guest
                </button>
                {newGuest.rsvp_status === "confirmed" && (
                  <button
                    type="button"
                    onClick={() => void submitNewGuest(true)}
                    className="rounded-lg bg-gradient-to-r from-[#4A1221] to-[#6B142B] text-amber-100 px-4 py-1.5 font-semibold hover:from-[#61182C] hover:to-[#7E1A35] shadow"
                  >
                    Add & Seat Live
                  </button>
                )}
              </div>
            </div>
          </form>
        )}

        {/* Guest Table */}
        <div className="flex-1 overflow-auto p-5">
          <table className="w-full text-left border-collapse text-xs">
            <thead>
              <tr className="border-b border-stone-300 text-[11px] uppercase tracking-wider text-stone-600">
                <th className="py-2 pr-3">Guest</th>
                <th className="py-2 px-2">Group</th>
                <th className="py-2 px-2">RSVP</th>
                <th className="py-2 px-2">Requirements</th>
                <th className="py-2 px-2">Assigned Table</th>
                <th className="py-2 pl-2 text-right">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-stone-200">
              {filtered.map((g) => {
                const tid = activePlan?.assignments[g.guest_id];
                const tnum = tid ? tableNumById.get(tid) : undefined;
                return (
                  <tr key={g.guest_id} className="hover:bg-white/70 transition">
                    <td className="py-2 pr-3">
                      <div className="flex items-center gap-2">
                        <span
                          className="w-6 h-6 rounded-full flex items-center justify-center text-[10px] font-bold text-white shrink-0"
                          style={{ backgroundColor: guestGroupColor(g) }}
                        >
                          {initials(g.name)}
                        </span>
                        <div>
                          <div className="font-semibold text-stone-900">{g.name}</div>
                          <div className="text-[10px] text-stone-500">
                            {g.guest_id}
                            {g.email ? ` · ${g.email}` : ""}
                            {g.role_note ? ` · ${g.role_note}` : ""}
                          </div>
                        </div>
                      </div>
                    </td>
                    <td className="py-2 px-2 text-stone-700">
                      <div>{g.group || "—"}</div>
                      {g.group && g.group_priority !== "none" && (
                        <div className="text-[10px] text-amber-800">{g.group_priority}</div>
                      )}
                    </td>
                    <td className="py-2 px-2">
                      <select
                        value={g.rsvp_status}
                        onChange={(e) =>
                          void onUpdateGuest({ ...g, rsvp_status: e.target.value as RsvpStatus })
                        }
                        className={`rounded-full px-2 py-0.5 text-[11px] font-semibold border ${
                          g.rsvp_status === "confirmed"
                            ? "bg-emerald-50 border-emerald-300 text-emerald-800"
                            : g.rsvp_status === "pending"
                            ? "bg-amber-50 border-amber-300 text-amber-800"
                            : "bg-stone-100 border-stone-300 text-stone-600"
                        }`}
                      >
                        <option value="confirmed">Confirmed</option>
                        <option value="pending">Pending</option>
                        <option value="declined">Declined</option>
                      </select>
                    </td>
                    <td className="py-2 px-2">
                      <div className="flex flex-wrap items-center gap-1">
                        {g.wheelchair_required && (
                          <span className="inline-flex items-center gap-0.5 rounded bg-teal-100 px-1.5 py-0.5 text-[10px] font-semibold text-teal-900">
                            <WheelchairIcon className="w-3 h-3" /> WC (2 seats)
                          </span>
                        )}
                        {g.draught_free_required && (
                          <span className="inline-flex items-center gap-0.5 rounded bg-sky-100 px-1.5 py-0.5 text-[10px] font-semibold text-sky-900">
                            <Wind className="w-3 h-3" /> No-Draught
                          </span>
                        )}
                        {g.must_not_sit_with.length > 0 && (
                          <span className="rounded bg-red-100 px-1.5 py-0.5 text-[10px] font-semibold text-red-900">
                            ≠ {g.must_not_sit_with.join(", ")}
                          </span>
                        )}
                      </div>
                    </td>
                    <td className="py-2 px-2">
                      {tnum ? (
                        <button
                          type="button"
                          onClick={() => onLocateGuest(g.guest_id, tid)}
                          className="inline-flex items-center gap-1 font-semibold text-[#4A1221] hover:underline"
                        >
                          <MapPin className="w-3 h-3" />
                          Table {tnum}
                        </button>
                      ) : (
                        <span className="text-stone-400">Unseated</span>
                      )}
                    </td>
                    <td className="py-2 pl-2 text-right">
                      <div className="inline-flex items-center gap-1.5">
                        <button
                          type="button"
                          onClick={() => onLocateGuest(g.guest_id, tid)}
                          className="rounded border border-stone-300 bg-white hover:bg-amber-50 px-2 py-0.5 text-[11px] font-medium"
                        >
                          Inspect
                        </button>
                        <button
                          type="button"
                          onClick={() => onDeleteGuest(g.guest_id)}
                          className="p-1 text-stone-400 hover:text-red-700"
                          title="Delete guest"
                        >
                          <Trash2 className="w-3.5 h-3.5" />
                        </button>
                      </div>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};
