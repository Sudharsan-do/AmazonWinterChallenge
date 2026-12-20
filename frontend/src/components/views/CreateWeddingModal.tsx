import React, { useState } from "react";
import { Sparkles, X } from "lucide-react";
import type { CreateWeddingRequest } from "../../types/wedding";

interface CreateWeddingModalProps {
  isBusy: boolean;
  onClose: () => void;
  onCreate: (req: CreateWeddingRequest) => Promise<void>;
}

export const CreateWeddingModal: React.FC<CreateWeddingModalProps> = ({
  isBusy,
  onClose,
  onCreate,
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

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    await onCreate(form);
    onClose();
  };

  return (
    <div className="fixed inset-0 z-40 bg-[#0A1424]/75 backdrop-blur-sm flex items-center justify-center p-4">
      <form
        onSubmit={handleSubmit}
        className="w-full max-w-lg bg-[#FAF5EB] rounded-2xl border border-amber-400/40 shadow-2xl overflow-hidden"
      >
        <div className="bg-[#3D0F1C] px-5 py-3.5 text-amber-50 flex items-center justify-between border-b border-amber-400/30">
          <div>
            <h2 className="font-display text-2xl font-bold text-amber-100">
              Create Custom Wedding Reception
            </h2>
            <p className="text-xs text-amber-200/80">
              Starts a fresh organiser workspace distinct from the sample demo data.
            </p>
          </div>
          <button
            type="button"
            onClick={onClose}
            className="p-1.5 rounded-lg text-amber-200 hover:bg-white/10"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        <div className="p-5 space-y-3 text-xs">
          <label className="block">
            <span className="font-semibold text-stone-700">Reception Title *</span>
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

          <div className="grid grid-cols-2 gap-3 pt-1">
            <label className="block">
              <span className="font-semibold text-stone-700">Hall Width (units)</span>
              <input
                type="number"
                min={12}
                max={90}
                value={form.width}
                onChange={(e) => setForm({ ...form, width: Number(e.target.value) || 56 })}
                className="mt-0.5 w-full rounded-lg border border-stone-300 bg-white px-3 py-1.5"
              />
            </label>
            <label className="block">
              <span className="font-semibold text-stone-700">Hall Depth (units)</span>
              <input
                type="number"
                min={10}
                max={70}
                value={form.height}
                onChange={(e) => setForm({ ...form, height: Number(e.target.value) || 44 })}
                className="mt-0.5 w-full rounded-lg border border-stone-300 bg-white px-3 py-1.5"
              />
            </label>
          </div>

          <div className="grid grid-cols-2 gap-3">
            <label className="block">
              <span className="font-semibold text-stone-700">Round Tables</span>
              <input
                type="number"
                min={1}
                max={80}
                value={form.table_count}
                onChange={(e) => setForm({ ...form, table_count: Number(e.target.value) || 60 })}
                className="mt-0.5 w-full rounded-lg border border-stone-300 bg-white px-3 py-1.5"
              />
            </label>
            <label className="block">
              <span className="font-semibold text-stone-700">Default Capacity / Table</span>
              <input
                type="number"
                min={4}
                max={40}
                value={form.default_capacity}
                onChange={(e) =>
                  setForm({ ...form, default_capacity: Number(e.target.value) || 7 })
                }
                className="mt-0.5 w-full rounded-lg border border-stone-300 bg-white px-3 py-1.5"
              />
            </label>
          </div>

          <div className="grid grid-cols-2 gap-3">
            <label className="block">
              <span className="font-semibold text-stone-700">Accessible Tables</span>
              <input
                type="number"
                min={0}
                max={form.table_count}
                value={form.accessible_table_count}
                onChange={(e) =>
                  setForm({ ...form, accessible_table_count: Number(e.target.value) || 0 })
                }
                className="mt-0.5 w-full rounded-lg border border-stone-300 bg-white px-3 py-1.5"
              />
            </label>
            <label className="block">
              <span className="font-semibold text-stone-700">Wheelchair Seats / Table</span>
              <input
                type="number"
                min={0}
                max={form.default_capacity}
                value={form.accessible_seats_per_table}
                onChange={(e) =>
                  setForm({ ...form, accessible_seats_per_table: Number(e.target.value) || 0 })
                }
                className="mt-0.5 w-full rounded-lg border border-stone-300 bg-white px-3 py-1.5"
              />
            </label>
          </div>
        </div>

        <div className="bg-[#F3E9D6] border-t border-amber-900/15 px-5 py-3 flex justify-end gap-2 text-xs">
          <button
            type="button"
            onClick={onClose}
            className="rounded-lg border border-stone-300 bg-white px-3.5 py-1.5 font-semibold text-stone-700"
          >
            Cancel
          </button>
          <button
            type="submit"
            disabled={isBusy}
            className="inline-flex items-center gap-1.5 rounded-lg bg-[#4A1221] hover:bg-[#61182C] text-amber-100 px-4 py-1.5 font-semibold"
          >
            <Sparkles className="w-3.5 h-3.5 text-amber-300" />
            Create Reception
          </button>
        </div>
      </form>
    </div>
  );
};
