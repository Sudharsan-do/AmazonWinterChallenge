import React, { useState } from "react";
import {
  CheckCircle2,
  Download,
  FileSpreadsheet,
  LogOut,
  Sparkles,
  Upload,
} from "lucide-react";
import { api } from "../../api/client";
import type { CreateWeddingRequest, WeddingState } from "../../types/wedding";
import { MarigoldIcon } from "../common/Icons";

interface OnboardingCsvSetupProps {
  organizerEmail: string;
  onOnboardingComplete: (state: WeddingState) => void;
  onSignOut: () => void;
}

export const OnboardingCsvSetup: React.FC<OnboardingCsvSetupProps> = ({
  organizerEmail,
  onOnboardingComplete,
  onSignOut,
}) => {
  const [form, setForm] = useState<CreateWeddingRequest>({
    wedding_name: "Meera & Rohan — Winter Reception",
    couple_names: "Meera Kapoor & Rohan Malhotra",
    event_date: "2026-12-20",
    width: 56,
    height: 44,
    table_count: 60,
    default_capacity: 7,
    accessible_table_count: 14,
    accessible_seats_per_table: 2,
  });

  const [csvFile, setCsvFile] = useState<File | null>(null);
  const [busy, setBusy] = useState(false);
  const [statusMsg, setStatusMsg] = useState<string | null>(null);
  const [errors, setErrors] = useState<string[]>([]);

  const handleImportAndLaunch = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!csvFile) {
      setErrors(["Please select your guest CSV or Excel file to import."]);
      return;
    }

    setBusy(true);
    setErrors([]);
    try {
      setStatusMsg("Creating wedding venue & tables...");
      await api.createWedding(form);

      setStatusMsg(`Importing guests from ${csvFile.name}...`);
      const importRes = await api.importGuests(csvFile, "replace");
      if (importRes.imported_count === 0) {
        await api.clearUserData().catch(() => undefined);
        setErrors(
          importRes.errors.length > 0
            ? importRes.errors.map(
              (er) =>
                `Row ${er.row_number}${er.column ? ` (${er.column})` : ""}: ${er.message}`
            )
            : ["No valid guest rows found in the uploaded file."]
        );
        setStatusMsg(null);
        setBusy(false);
        return;
      }

      setStatusMsg(
        `Imported ${importRes.imported_count} guests (${importRes.errors.length} skipped). Running seating solver...`
      );
      const solved = await api.solve({
        preserve_existing: false,
        as_proposal: false,
      });
      onOnboardingComplete(solved);
    } catch (ex) {
      setErrors([ex instanceof Error ? ex.message : "Failed to complete CSV onboarding."]);
      setStatusMsg(null);
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="min-h-screen bg-[#0D1829] text-[#2D1E17] flex items-center justify-center p-4">
      <div className="w-full max-w-xl rounded-2xl border border-[#C9A96E]/60 bg-[#FAF5EB] shadow-2xl overflow-hidden">
        <div className="bg-[#3D0F1C] px-6 py-4 text-amber-50 flex items-center justify-between border-b border-amber-400/30">
          <div className="flex items-center gap-2.5">
            <MarigoldIcon className="w-6 h-6 text-amber-300" />
            <div>
              <h1 className="font-display text-2xl font-bold text-amber-100">
                Setup Reception &amp; Import Guest CSV
              </h1>
              <p className="text-[11px] text-amber-200/80">
                Step 2 of 2 · Verified as {organizerEmail}
              </p>
            </div>
          </div>
          <button
            type="button"
            onClick={onSignOut}
            className="inline-flex items-center gap-1 rounded-lg bg-white/10 hover:bg-white/20 px-2.5 py-1.5 text-[11px] text-amber-100"
          >
            <LogOut className="w-3.5 h-3.5" />
            Sign Out
          </button>
        </div>

        <form onSubmit={handleImportAndLaunch} className="p-6 space-y-4 text-xs">
          {/* Guest CSV Dropzone */}
          <div className="rounded-xl border-2 border-dashed border-[#C9A96E] bg-[#FFFDF8] p-4 space-y-2.5">
            <div className="flex items-center justify-between gap-2">
              <div className="flex items-center gap-2 font-semibold text-[#3D0F1C] text-sm">
                <FileSpreadsheet className="w-4 h-4 text-[#B45309]" />
                1. Upload Guest CSV / Excel File *
              </div>
              <a
                href="/api/guests/template.csv"
                download="shaadi_guests_template.csv"
                className="inline-flex items-center gap-1 rounded-lg border border-stone-300 bg-white hover:bg-stone-50 px-2.5 py-1 text-[11px] font-semibold text-stone-700"
              >
                <Download className="w-3 h-3" />
                Sample Template CSV
              </a>
            </div>
            <p className="text-[11px] text-stone-600">
              Upload your guest roster (e.g. <code>data/onboarding_guests.csv</code>). Computer-generated RSVP tokens are automatically created in the database for every imported guest.
            </p>
            <label className="flex items-center justify-between gap-3 rounded-xl border border-stone-300 bg-white px-3.5 py-2.5 cursor-pointer hover:border-[#4A1221]">
              <div className="flex items-center gap-2.5 min-w-0">
                <Upload className="w-4 h-4 text-[#4A1221] shrink-0" />
                <span className="truncate font-medium text-stone-800">
                  {csvFile
                    ? `${csvFile.name} (${Math.max(1, Math.round(csvFile.size / 1024))} KB)`
                    : "Choose .csv or .xlsx guest file..."}
                </span>
              </div>
              {csvFile && <CheckCircle2 className="w-4 h-4 text-emerald-700 shrink-0" />}
              <input
                type="file"
                accept=".csv,.xlsx"
                className="sr-only"
                onChange={(e) => {
                  setCsvFile(e.target.files?.[0] ?? null);
                  setErrors([]);
                }}
              />
            </label>
          </div>

          {/* Reception & Hall Settings */}
          <div className="space-y-3">
            <div className="font-semibold text-[#3D0F1C] text-sm">
              2. Reception &amp; Venue Setup
            </div>
            <label className="block">
              <span className="font-semibold text-stone-700">Reception Title</span>
              <input
                type="text"
                required
                value={form.wedding_name}
                onChange={(e) => setForm({ ...form, wedding_name: e.target.value })}
                className="mt-0.5 w-full rounded-lg border border-stone-300 bg-white px-3 py-1.5"
              />
            </label>
            <div className="grid grid-cols-2 gap-3">
              <label className="block">
                <span className="font-semibold text-stone-700">Couple Names</span>
                <input
                  type="text"
                  value={form.couple_names}
                  onChange={(e) => setForm({ ...form, couple_names: e.target.value })}
                  className="mt-0.5 w-full rounded-lg border border-stone-300 bg-white px-3 py-1.5"
                />
              </label>
              <label className="block">
                <span className="font-semibold text-stone-700">Reception Date</span>
                <input
                  type="date"
                  value={form.event_date}
                  onChange={(e) => setForm({ ...form, event_date: e.target.value })}
                  className="mt-0.5 w-full rounded-lg border border-stone-300 bg-white px-3 py-1.5"
                />
              </label>
            </div>
            <div className="grid grid-cols-4 gap-2">
              <label className="block">
                <span className="font-semibold text-stone-700">Tables</span>
                <input
                  type="number"
                  min={1}
                  max={80}
                  value={form.table_count}
                  onChange={(e) =>
                    setForm({ ...form, table_count: Number(e.target.value) || 60 })
                  }
                  className="mt-0.5 w-full rounded-lg border border-stone-300 bg-white px-2.5 py-1.5"
                />
              </label>
              <label className="block">
                <span className="font-semibold text-stone-700">Seats / Table</span>
                <input
                  type="number"
                  min={4}
                  max={40}
                  value={form.default_capacity}
                  onChange={(e) =>
                    setForm({ ...form, default_capacity: Number(e.target.value) || 7 })
                  }
                  className="mt-0.5 w-full rounded-lg border border-stone-300 bg-white px-2.5 py-1.5"
                />
              </label>
              <label className="block">
                <span className="font-semibold text-stone-700">Width</span>
                <input
                  type="number"
                  min={12}
                  max={90}
                  value={form.width}
                  onChange={(e) => setForm({ ...form, width: Number(e.target.value) || 56 })}
                  className="mt-0.5 w-full rounded-lg border border-stone-300 bg-white px-2.5 py-1.5"
                />
              </label>
              <label className="block">
                <span className="font-semibold text-stone-700">Depth</span>
                <input
                  type="number"
                  min={10}
                  max={70}
                  value={form.height}
                  onChange={(e) => setForm({ ...form, height: Number(e.target.value) || 44 })}
                  className="mt-0.5 w-full rounded-lg border border-stone-300 bg-white px-2.5 py-1.5"
                />
              </label>
            </div>
          </div>

          {statusMsg && (
            <div className="rounded-lg bg-amber-50 border border-amber-200 px-3 py-2 text-amber-900">
              {statusMsg}
            </div>
          )}

          {errors.length > 0 && (
            <div className="rounded-lg bg-rose-50 border border-rose-200 px-3 py-2 text-rose-800 max-h-28 overflow-y-auto space-y-0.5">
              {errors.map((er, i) => (
                <div key={i}>{er}</div>
              ))}
            </div>
          )}

          <div className="pt-1">
            <button
              type="submit"
              disabled={busy}
              className="w-full inline-flex items-center justify-center gap-2 rounded-xl bg-[#4A1221] hover:bg-[#61182C] text-amber-100 px-4 py-2.5 text-xs font-semibold transition disabled:opacity-50"
            >
              <Sparkles className="w-4 h-4 text-amber-300" />
              {busy ? "Setting Up Hall..." : "Create Reception & Import CSV"}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};
