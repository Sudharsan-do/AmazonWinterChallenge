import React, { useEffect, useState } from "react";
import { CheckCircle2, Sparkles, XCircle } from "lucide-react";
import { api } from "../../api/client";
import type { PublicRsvpInfoResponse } from "../../types/wedding";
import { MarigoldIcon } from "../common/Icons";
import { WinterSnowfall } from "../common/WinterSnowfall";

interface PublicRsvpViewProps {
  token: string;
  initialChoice?: string | null;
}

export const PublicRsvpView: React.FC<PublicRsvpViewProps> = ({
  token,
  initialChoice,
}) => {
  const [info, setInfo] = useState<PublicRsvpInfoResponse | null>(null);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState<string | null>(null);

  useEffect(() => {
    let active = true;
    void (async () => {
      try {
        if (initialChoice === "confirmed" || initialChoice === "declined") {
          const updated = await api.respondPublicRsvp(token, initialChoice);
          if (active) setInfo(updated);
        } else {
          const data = await api.getPublicRsvpInfo(token);
          if (active) setInfo(data);
        }
      } catch (ex) {
        if (active) {
          setErr(ex instanceof Error ? ex.message : "Failed to load invitation.");
        }
      }
    })();
    return () => {
      active = false;
    };
  }, [token, initialChoice]);

  const handleRespond = async (choice: "confirmed" | "declined") => {
    setBusy(true);
    setErr(null);
    try {
      const updated = await api.respondPublicRsvp(token, choice);
      setInfo(updated);
    } catch (ex) {
      setErr(ex instanceof Error ? ex.message : "Failed to update RSVP.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="relative min-h-screen bg-[#0D1829] text-[#2D1E17] flex items-center justify-center p-4 overflow-hidden">
      <WinterSnowfall mode="flurry" showAtmosphere />
      <div className="relative z-10 w-full max-w-lg rounded-2xl border-2 border-[#C9A96E] bg-[#FAF5EB]/96 backdrop-blur-md shadow-[0_24px_60px_rgba(4,10,22,0.58)] overflow-hidden">
        <div className="bg-[#3D0F1C] px-6 py-5 text-center text-amber-50 border-b border-[#C9A96E]/60">
          <div className="inline-flex items-center gap-1.5 text-[11px] uppercase tracking-[0.2em] text-amber-300">
            <MarigoldIcon className="w-4 h-4" />
            Winter Wedding Invitation
          </div>
          <h1 className="mt-1 font-display text-3xl font-bold text-amber-100">
            {info?.couple_names || info?.wedding_name || "Shaadi Reception"}
          </h1>
          {info?.event_date && (
            <p className="mt-1 text-xs text-amber-200/85">{info.event_date}</p>
          )}
        </div>

        <div className="p-6 space-y-5 text-xs">
          {err && (
            <div className="rounded-xl bg-rose-50 border border-rose-200 p-3 text-rose-800">
              {err}
            </div>
          )}

          {!info ? (
            <div className="text-center py-6 text-stone-600">
              Verifying your invitation pass...
            </div>
          ) : !info.valid ? (
            <div className="rounded-xl bg-rose-50 border border-rose-200 p-4 text-center text-rose-900">
              <div className="font-bold text-sm">Invalid or Expired Invitation Link</div>
              <p className="mt-1">{info.reason}</p>
            </div>
          ) : (
            <>
              <div className="text-center space-y-1">
                <div className="text-base font-semibold text-[#3D0F1C]">
                  Namaste {info.guest_name}
                </div>
                <div className="text-stone-600">
                  {info.group ? `${info.group} · ` : ""}Guest ID: {info.guest_id}
                </div>
                <div className="pt-1">
                  <span
                    className={`inline-flex items-center gap-1 rounded-full px-3 py-1 text-xs font-bold ${
                      info.rsvp_status === "confirmed"
                        ? "bg-emerald-100 text-emerald-900 border border-emerald-300"
                        : info.rsvp_status === "declined"
                          ? "bg-rose-100 text-rose-900 border border-rose-300"
                          : "bg-amber-100 text-amber-900 border border-amber-300"
                    }`}
                  >
                    <Sparkles className="w-3.5 h-3.5" />
                    Current RSVP Status: {info.rsvp_status?.toUpperCase()}
                  </span>
                </div>
              </div>

              <div className="grid grid-cols-2 gap-3">
                <button
                  type="button"
                  disabled={busy}
                  onClick={() => void handleRespond("confirmed")}
                  className={`inline-flex items-center justify-center gap-1.5 rounded-xl px-4 py-2.5 font-semibold transition ${
                    info.rsvp_status === "confirmed"
                      ? "bg-emerald-700 text-white ring-2 ring-emerald-300"
                      : "bg-emerald-600 hover:bg-emerald-700 text-white"
                  }`}
                >
                  <CheckCircle2 className="w-4 h-4" />
                  Yes, I Will Attend
                </button>
                <button
                  type="button"
                  disabled={busy}
                  onClick={() => void handleRespond("declined")}
                  className={`inline-flex items-center justify-center gap-1.5 rounded-xl px-4 py-2.5 font-semibold border transition ${
                    info.rsvp_status === "declined"
                      ? "bg-rose-700 text-white border-rose-700"
                      : "bg-white hover:bg-rose-50 text-rose-900 border-rose-300"
                  }`}
                >
                  <XCircle className="w-4 h-4" />
                  Regretfully Decline
                </button>
              </div>

              {info.qr_data_url && info.rsvp_status !== "declined" && (
                <div className="rounded-2xl border border-[#C9A96E]/60 bg-white p-4 text-center space-y-2">
                  <div className="font-bold text-[#4A1221]">
                    Your Venue Entry QR Pass
                  </div>
                  <img
                    src={info.qr_data_url}
                    alt="Guest Entry QR Pass"
                    className="mx-auto w-44 h-44 rounded-xl border border-stone-200"
                  />
                  <p className="text-[11px] text-stone-500">
                    Present this QR pass at the entrance scanner upon arrival.
                  </p>
                </div>
              )}
            </>
          )}
        </div>
      </div>
    </div>
  );
};
