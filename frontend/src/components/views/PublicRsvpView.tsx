import React, { useEffect, useRef, useState } from "react";
import {
  CalendarCheck2,
  CheckCircle2,
  Download,
  Heart,
  Loader2,
  QrCode,
  Sparkles,
  XCircle,
} from "lucide-react";
import { api } from "../../api/client";
import type { PublicRsvpInfoResponse } from "../../types/wedding";
import { MarigoldIcon } from "../common/Icons";
import { WinterSnowfall } from "../common/WinterSnowfall";

interface PublicRsvpViewProps {
  token: string;
  initialChoice?: string | null;
}

const COOLDOWN_SECONDS = 4;

const CONFETTI_PIECES = [
  { left: "10%", color: "#F59E0B", x: "-22px", r: "180deg", delay: "0.02s", dur: "1.3s" },
  { left: "18%", color: "#10B981", x: "16px", r: "-200deg", delay: "0.08s", dur: "1.45s" },
  { left: "26%", color: "#FBBF24", x: "-14px", r: "260deg", delay: "0.05s", dur: "1.35s" },
  { left: "34%", color: "#D97706", x: "24px", r: "-160deg", delay: "0.12s", dur: "1.5s" },
  { left: "42%", color: "#34D399", x: "-18px", r: "210deg", delay: "0.03s", dur: "1.4s" },
  { left: "50%", color: "#FDE68A", x: "12px", r: "-240deg", delay: "0.1s", dur: "1.35s" },
  { left: "58%", color: "#9F1239", x: "20px", r: "190deg", delay: "0.04s", dur: "1.5s" },
  { left: "66%", color: "#F59E0B", x: "-24px", r: "-180deg", delay: "0.09s", dur: "1.4s" },
  { left: "74%", color: "#10B981", x: "14px", r: "240deg", delay: "0.06s", dur: "1.35s" },
  { left: "82%", color: "#FBBF24", x: "-16px", r: "-220deg", delay: "0.14s", dur: "1.45s" },
  { left: "90%", color: "#C9A96E", x: "18px", r: "170deg", delay: "0.07s", dur: "1.3s" },
];

export const PublicRsvpView: React.FC<PublicRsvpViewProps> = ({
  token,
  initialChoice,
}) => {
  const [info, setInfo] = useState<PublicRsvpInfoResponse | null>(null);
  const [busyChoice, setBusyChoice] = useState<"confirmed" | "declined" | null>(null);
  const [showDeclineConfirm, setShowDeclineConfirm] = useState(false);
  const [cooldownSec, setCooldownSec] = useState(0);
  const [celebrateKey, setCelebrateKey] = useState(0);
  const [justUpdated, setJustUpdated] = useState<"confirmed" | "declined" | null>(null);
  const [err, setErr] = useState<string | null>(null);

  const inFlightRef = useRef(false);
  const initKeyRef = useRef<string | null>(null);

  useEffect(() => {
    if (cooldownSec <= 0) return;
    const id = window.setTimeout(() => setCooldownSec((prev) => Math.max(0, prev - 1)), 1000);
    return () => window.clearTimeout(id);
  }, [cooldownSec]);

  useEffect(() => {
    const key = `${token}::${initialChoice ?? ""}`;
    if (initKeyRef.current === key) return;
    initKeyRef.current = key;

    let active = true;
    void (async () => {
      try {
        if (initialChoice === "confirmed" || initialChoice === "declined") {
          setBusyChoice(initialChoice);
          const updated = await api.respondPublicRsvp(token, initialChoice);
          if (!active) return;
          setInfo(updated);
          if (updated.valid) {
            setJustUpdated(initialChoice);
            if (initialChoice === "confirmed") {
              setCelebrateKey((k) => k + 1);
            }
            setCooldownSec(COOLDOWN_SECONDS);
          }
          // Remove choice param from URL so refreshing does not re-submit RSVP.
          try {
            const url = new URL(window.location.href);
            url.searchParams.delete("choice");
            url.searchParams.delete("rsvp");
            window.history.replaceState({}, "", url.toString());
          } catch {
            // ignore history errors in restricted frames
          }
        } else {
          const data = await api.getPublicRsvpInfo(token);
          if (active) setInfo(data);
        }
      } catch (ex) {
        if (active) {
          setErr(ex instanceof Error ? ex.message : "Failed to load invitation.");
        }
      } finally {
        if (active) setBusyChoice(null);
      }
    })();

    return () => {
      active = false;
    };
  }, [token, initialChoice]);

  const busy = busyChoice !== null;
  const actionsLocked = busy || cooldownSec > 0;

  const handleRespond = async (choice: "confirmed" | "declined") => {
    // Hard guard against duplicate/spam clicks even within the same tick.
    if (inFlightRef.current || cooldownSec > 0) return;
    if (info?.rsvp_status === choice) return;

    inFlightRef.current = true;
    setBusyChoice(choice);
    setErr(null);
    setShowDeclineConfirm(false);

    try {
      const updated = await api.respondPublicRsvp(token, choice);
      setInfo(updated);
      if (updated.valid) {
        setJustUpdated(choice);
        if (choice === "confirmed") {
          setCelebrateKey((k) => k + 1);
        }
        setCooldownSec(COOLDOWN_SECONDS);
      }
    } catch (ex) {
      setErr(ex instanceof Error ? ex.message : "Failed to update RSVP. Please try again.");
    } finally {
      inFlightRef.current = false;
      setBusyChoice(null);
    }
  };

  const handleDownloadQr = () => {
    if (!info?.qr_data_url) return;
    const link = document.createElement("a");
    link.href = info.qr_data_url;
    const safeName = (info.guest_name || info.guest_id || "guest")
      .toLowerCase()
      .replace(/[^a-z0-9]+/g, "-")
      .replace(/^-|-$/g, "");
    link.download = `shaadi-entry-pass-${safeName || "guest"}.png`;
    document.body.appendChild(link);
    link.click();
    link.remove();
  };

  const status = info?.rsvp_status;

  return (
    <div className="relative min-h-screen bg-[#0D1829] text-[#2D1E17] flex items-center justify-center p-4 overflow-hidden">
      <WinterSnowfall mode="flurry" showAtmosphere />
      <div className="relative z-10 w-full max-w-lg rounded-2xl border-2 border-[#C9A96E] bg-[#FAF5EB]/96 backdrop-blur-md shadow-[0_24px_60px_rgba(4,10,22,0.58)] overflow-hidden">
        <div className="relative bg-[#3D0F1C] px-6 py-5 text-center text-amber-50 border-b border-[#C9A96E]/60 overflow-hidden">
          {celebrateKey > 0 && status === "confirmed" && (
            <div
              key={celebrateKey}
              aria-hidden="true"
              className="pointer-events-none absolute inset-0 overflow-hidden"
            >
              {CONFETTI_PIECES.map((piece, idx) => (
                <span
                  key={idx}
                  className="anim-rsvp-confetti absolute top-0 w-2 h-2.5 rounded-[2px]"
                  style={
                    {
                      left: piece.left,
                      backgroundColor: piece.color,
                      "--cf-x": piece.x,
                      "--cf-r": piece.r,
                      "--cf-delay": piece.delay,
                      "--cf-dur": piece.dur,
                    } as React.CSSProperties
                  }
                />
              ))}
            </div>
          )}
          <div className="relative inline-flex items-center gap-1.5 text-[11px] uppercase tracking-[0.2em] text-amber-300">
            <MarigoldIcon className="w-4 h-4" />
            Winter Wedding Invitation
          </div>
          <h1 className="relative mt-1 font-display text-3xl font-bold text-amber-100">
            {info?.couple_names || info?.wedding_name || "Shaadi Reception"}
          </h1>
          {info?.event_date && (
            <p className="relative mt-1 text-xs text-amber-200/85">{info.event_date}</p>
          )}
        </div>

        <div className="p-6 space-y-5 text-xs">
          {err && (
            <div
              role="alert"
              className="rounded-xl bg-rose-50 border border-rose-200 p-3 text-rose-800 anim-rsvp-in"
            >
              {err}
            </div>
          )}

          {!info ? (
            <div className="text-center py-8 text-stone-600 flex flex-col items-center gap-2.5">
              <Loader2 className="w-5 h-5 animate-spin text-[#8B2635]" />
              <span>
                {busyChoice === "confirmed"
                  ? "Saving your seat and preparing your QR pass..."
                  : busyChoice === "declined"
                    ? "Updating your RSVP..."
                    : "Verifying your invitation pass..."}
              </span>
            </div>
          ) : !info.valid ? (
            <div className="rounded-xl bg-rose-50 border border-rose-200 p-4 text-center text-rose-900 anim-rsvp-in">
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
                <div className="pt-1.5">
                  <span
                    className={`inline-flex items-center gap-1.5 rounded-full px-3.5 py-1 text-xs font-bold transition-colors ${
                      status === "confirmed"
                        ? "bg-emerald-100 text-emerald-900 border border-emerald-300"
                        : status === "declined"
                          ? "bg-rose-100 text-rose-900 border border-rose-200"
                          : "bg-amber-100 text-amber-900 border border-amber-300"
                    }`}
                  >
                    <Sparkles className="w-3.5 h-3.5" />
                    {status === "confirmed"
                      ? "RSVP Confirmed — Seat Reserved"
                      : status === "declined"
                        ? "RSVP Declined"
                        : "Awaiting Your Reply"}
                  </span>
                </div>
              </div>

              {/* Busy overlay banner when switching states */}
              {busy && (
                <div className="rounded-xl border border-[#C9A96E]/60 bg-amber-50/90 px-4 py-3 flex items-center justify-center gap-2 text-[#4A1221] font-medium anim-rsvp-in">
                  <Loader2 className="w-4 h-4 animate-spin text-[#8B2635]" />
                  {busyChoice === "confirmed"
                    ? "Reserving your seat & updating your QR pass..."
                    : "Releasing your seat gently..."}
                </div>
              )}

              {/* STATE 1: Pending — show both choices */}
              {status !== "confirmed" && status !== "declined" && (
                <div className="space-y-3 anim-rsvp-in">
                  <p className="text-center text-stone-600 leading-relaxed">
                    Please let us know if you can join us for an unforgettable evening of warmth,
                    music, and winter cheer.
                  </p>
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                    <button
                      type="button"
                      disabled={actionsLocked}
                      onClick={() => void handleRespond("confirmed")}
                      className="inline-flex items-center justify-center gap-1.5 rounded-xl px-4 py-3 font-semibold text-white bg-emerald-600 hover:bg-emerald-700 disabled:opacity-60 disabled:cursor-not-allowed shadow-sm transition cursor-pointer"
                    >
                      {busyChoice === "confirmed" ? (
                        <Loader2 className="w-4 h-4 animate-spin" />
                      ) : (
                        <CheckCircle2 className="w-4 h-4" />
                      )}
                      Yes, I Will Attend
                    </button>
                    <button
                      type="button"
                      disabled={actionsLocked}
                      onClick={() => void handleRespond("declined")}
                      className="inline-flex items-center justify-center gap-1.5 rounded-xl px-4 py-3 font-semibold border border-rose-300 bg-white hover:bg-rose-50 text-rose-900 disabled:opacity-60 disabled:cursor-not-allowed transition cursor-pointer"
                    >
                      {busyChoice === "declined" ? (
                        <Loader2 className="w-4 h-4 animate-spin" />
                      ) : (
                        <XCircle className="w-4 h-4" />
                      )}
                      Regretfully Decline
                    </button>
                  </div>
                </div>
              )}

              {/* STATE 2: Confirmed — celebratory transition, next steps, QR pass, subtle change-of-mind decline */}
              {status === "confirmed" && (
                <div key={`confirmed-${celebrateKey}`} className="space-y-4 anim-rsvp-in">
                  <div className="rounded-2xl border border-emerald-200 bg-emerald-50/90 p-4 text-center space-y-2">
                    <div className="mx-auto w-11 h-11 rounded-full bg-emerald-600 text-white flex items-center justify-center shadow-sm anim-rsvp-pop">
                      <CheckCircle2 className="w-6 h-6" />
                    </div>
                    <div className="text-sm font-bold text-emerald-950">
                      {justUpdated === "confirmed"
                        ? "Yay! You’re officially on the list!"
                        : "You’re all set for the wedding!"}
                    </div>
                    <p className="text-[11px] text-emerald-900/85 leading-relaxed">
                      We’ve reserved your seat automatically and kept your family & comfort
                      preferences in mind. Here’s what happens next:
                    </p>
                  </div>

                  {/* What happens next strip */}
                  <div className="grid grid-cols-3 gap-2 text-center">
                    <div className="rounded-xl border border-[#C9A96E]/45 bg-white/85 px-2 py-2.5 space-y-1">
                      <CalendarCheck2 className="w-4 h-4 mx-auto text-emerald-700" />
                      <div className="font-bold text-[10px] text-[#3D0F1C]">1. Seat Saved</div>
                      <div className="text-[10px] text-stone-500 leading-tight">
                        Confirmed on the plan
                      </div>
                    </div>
                    <div className="rounded-xl border border-[#C9A96E]/45 bg-white/85 px-2 py-2.5 space-y-1">
                      <Download className="w-4 h-4 mx-auto text-[#8B2635]" />
                      <div className="font-bold text-[10px] text-[#3D0F1C]">2. Save QR</div>
                      <div className="text-[10px] text-stone-500 leading-tight">
                        Download or screenshot
                      </div>
                    </div>
                    <div className="rounded-xl border border-[#C9A96E]/45 bg-white/85 px-2 py-2.5 space-y-1">
                      <QrCode className="w-4 h-4 mx-auto text-amber-700" />
                      <div className="font-bold text-[10px] text-[#3D0F1C]">3. Scan & Enjoy</div>
                      <div className="text-[10px] text-stone-500 leading-tight">
                        Show at the entrance
                      </div>
                    </div>
                  </div>

                  {/* QR Pass card */}
                  {info.qr_data_url && (
                    <div className="rounded-2xl border border-[#C9A96E]/70 bg-white p-4 text-center space-y-2.5 shadow-sm">
                      <div className="font-bold text-[#4A1221] text-sm">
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
                      <button
                        type="button"
                        onClick={handleDownloadQr}
                        className="inline-flex items-center justify-center gap-1.5 rounded-lg border border-[#C9A96E] bg-[#FAF5EB] hover:bg-amber-50 px-3.5 py-1.5 text-[11px] font-semibold text-[#4A1221] transition cursor-pointer"
                      >
                        <Download className="w-3.5 h-3.5" />
                        Download QR Pass
                      </button>
                    </div>
                  )}

                  {/* Subtle decline option if plans change */}
                  <div className="pt-1 border-t border-stone-200/80 text-center">
                    {!showDeclineConfirm ? (
                      <div className="space-y-1">
                        <button
                          type="button"
                          disabled={actionsLocked}
                          onClick={() => setShowDeclineConfirm(true)}
                          className="text-[11px] text-stone-500 hover:text-rose-700 underline underline-offset-2 disabled:opacity-50 disabled:cursor-not-allowed transition cursor-pointer"
                        >
                          Plans changed? I need to decline
                        </button>
                        {cooldownSec > 0 && (
                          <div className="text-[10px] text-stone-400">
                            RSVP saved · you can change this in {cooldownSec}s
                          </div>
                        )}
                      </div>
                    ) : (
                      <div className="rounded-xl border border-rose-200 bg-rose-50/90 p-3.5 space-y-2.5 text-center anim-rsvp-in">
                        <div className="font-semibold text-rose-950 text-xs">
                          Wait — are you sure? We’ll miss you on the dance floor!
                        </div>
                        <p className="text-[11px] text-rose-900/80">
                          Declining will release your seat so another guest can sit warm and cozy.
                          You can always come back and accept later if plans open up!
                        </p>
                        <div className="flex items-center justify-center gap-2">
                          <button
                            type="button"
                            disabled={busy}
                            onClick={() => setShowDeclineConfirm(false)}
                            className="rounded-lg bg-white border border-stone-300 hover:bg-stone-50 px-3 py-1.5 text-[11px] font-semibold text-stone-700 transition cursor-pointer"
                          >
                            Keep My Seat
                          </button>
                          <button
                            type="button"
                            disabled={actionsLocked}
                            onClick={() => void handleRespond("declined")}
                            className="inline-flex items-center gap-1 rounded-lg bg-rose-600 hover:bg-rose-700 disabled:opacity-60 px-3 py-1.5 text-[11px] font-semibold text-white transition cursor-pointer"
                          >
                            {busyChoice === "declined" ? (
                              <Loader2 className="w-3.5 h-3.5 animate-spin" />
                            ) : (
                              <XCircle className="w-3.5 h-3.5" />
                            )}
                            Yes, Decline Seat
                          </button>
                        </div>
                      </div>
                    )}
                  </div>
                </div>
              )}

              {/* STATE 3: Declined — cute warm "changed your mind?" card */}
              {status === "declined" && (
                <div className="space-y-4 anim-rsvp-in">
                  <div className="rounded-2xl border border-[#E7C8C2] bg-[#FFF6F2] p-5 text-center space-y-2.5">
                    <div className="mx-auto w-12 h-12 rounded-full bg-[#FCE4E0] border border-[#E7B5AD] text-[#9F3A48] flex items-center justify-center anim-rsvp-pop">
                      <Heart className="w-6 h-6" />
                    </div>
                    <div className="text-sm font-bold text-[#4A1221]">
                      We’ll miss you at the celebration!
                    </div>
                    <p className="text-[11px] text-stone-600 leading-relaxed max-w-sm mx-auto">
                      {justUpdated === "declined"
                        ? "No hard feelings at all — we’ve gently released your seat for now. Winter calendars can be wild! Sending you lots of warmth."
                        : "Your seat is currently released. Sending you warm wishes for the winter season!"}
                    </p>
                    <p className="text-[11px] text-[#8B2635] font-medium">
                      If your plans magically clear up, we’d still love to save you a spot.
                    </p>
                  </div>

                  <div className="space-y-2 text-center">
                    <button
                      type="button"
                      disabled={actionsLocked}
                      onClick={() => void handleRespond("confirmed")}
                      className="w-full inline-flex items-center justify-center gap-2 rounded-xl px-4 py-3 font-semibold text-white bg-emerald-600 hover:bg-emerald-700 disabled:opacity-60 disabled:cursor-not-allowed shadow-sm transition cursor-pointer"
                    >
                      {busyChoice === "confirmed" ? (
                        <Loader2 className="w-4 h-4 animate-spin" />
                      ) : (
                        <Sparkles className="w-4 h-4" />
                      )}
                      Changed My Mind — I Can Make It!
                    </button>
                    {cooldownSec > 0 ? (
                      <div className="text-[10px] text-stone-400">
                        Response saved · you can change your mind again in {cooldownSec}s
                      </div>
                    ) : (
                      <div className="text-[10px] text-stone-400">
                        Your invitation link stays valid if you decide to join us later.
                      </div>
                    )}
                  </div>
                </div>
              )}
            </>
          )}
        </div>
      </div>
    </div>
  );
};
