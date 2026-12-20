import React, { useState } from "react";
import { KeyRound, LogIn, Mail, RefreshCw, ShieldCheck } from "lucide-react";
import { api } from "../../api/client";
import { saveSession, startCognitoLogin } from "../../auth/cognitoAuth";
import type { AuthConfig } from "../../types/wedding";
import { MarigoldIcon } from "../common/Icons";

interface OnboardingAuthGateProps {
  authConfig: AuthConfig | null;
  onAuthenticated: () => Promise<void>;
}

export const OnboardingAuthGate: React.FC<OnboardingAuthGateProps> = ({
  authConfig,
  onAuthenticated,
}) => {
  const [organizerEmail, setOrganizerEmail] = useState(
    authConfig?.test_recipient_email || "sudharraj2205@gmail.com"
  );
  const [otpStage, setOtpStage] = useState<"email" | "verify">("email");
  const [otpCode, setOtpCode] = useState("");
  const [otpHint, setOtpHint] = useState<string | null>(null);
  const [transport, setTransport] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState<string | null>(null);

  const handleCognitoSignIn = async () => {
    if (!authConfig) return;
    setErr(null);
    try {
      await startCognitoLogin(authConfig);
    } catch (ex) {
      setErr(ex instanceof Error ? ex.message : "Cognito login failed.");
    }
  };

  const handleRequestOtp = async (e: React.FormEvent) => {
    e.preventDefault();
    setErr(null);
    setBusy(true);
    try {
      const res = await api.requestOrganizerOtp(organizerEmail.trim());
      setOrganizerEmail(res.email);
      setOtpHint(res.test_mode_hint ?? null);
      setTransport(res.delivery_transport);
      setOtpCode("");
      setOtpStage("verify");
    } catch (ex) {
      setErr(ex instanceof Error ? ex.message : "Failed to send verification code.");
    } finally {
      setBusy(false);
    }
  };

  const handleVerifyOtp = async (e: React.FormEvent) => {
    e.preventDefault();
    setErr(null);
    setBusy(true);
    try {
      const res = await api.verifyOrganizerOtp(organizerEmail.trim(), otpCode.trim());
      saveSession({
        mode: "otp",
        email: res.user.email,
        idToken: res.access_token,
        expiresAt: Date.now() + res.expires_in_seconds * 1000,
      });
      await onAuthenticated();
    } catch (ex) {
      setErr(ex instanceof Error ? ex.message : "Invalid verification code.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="min-h-screen bg-[#0D1829] text-[#2D1E17] flex items-center justify-center p-4">
      <div className="w-full max-w-md rounded-2xl border border-[#C9A96E]/60 bg-[#FAF5EB] shadow-2xl overflow-hidden">
        <div className="bg-[#3D0F1C] px-6 py-4 text-amber-50 flex items-center justify-between border-b border-amber-400/30">
          <div className="flex items-center gap-2.5">
            <MarigoldIcon className="w-6 h-6 text-amber-300" />
            <div>
              <h1 className="font-display text-2xl font-bold text-amber-100">
                Shaadi Seating Solver
              </h1>
              <p className="text-[11px] text-amber-200/80">
                {authConfig?.cognito_enabled
                  ? `Protected by Amazon Cognito (${authConfig.region})`
                  : "Step 1 of 2 · Organizer Gmail OTP Verification"}
              </p>
            </div>
          </div>
          <ShieldCheck className="w-5 h-5 text-emerald-300" />
        </div>

        <div className="p-6 space-y-4 text-xs">
          {authConfig?.cognito_enabled && authConfig.cognito_domain && authConfig.app_client_id && (
            <div className="space-y-3">
              <p className="text-stone-700 leading-relaxed">
                Sign in as the reception organizer with Amazon Cognito, then upload your guest CSV to initialize your venue.
              </p>
              <button
                type="button"
                onClick={() => void handleCognitoSignIn()}
                className="w-full inline-flex items-center justify-center gap-2 rounded-xl bg-[#4A1221] hover:bg-[#61182C] text-amber-100 px-4 py-2.5 text-xs font-semibold transition"
              >
                <LogIn className="w-4 h-4 text-amber-300" />
                Sign In with Amazon Cognito (PKCE)
              </button>
              <div className="relative flex items-center py-1">
                <div className="flex-grow border-t border-stone-300" />
                <span className="mx-2 text-[10px] uppercase tracking-wider text-stone-500">
                  or verify with Email OTP
                </span>
                <div className="flex-grow border-t border-stone-300" />
              </div>
            </div>
          )}

          {otpStage === "email" ? (
            <form onSubmit={handleRequestOtp} className="space-y-4">
              <p className="text-stone-700 leading-relaxed">
                Enter your organizer Gmail/email to receive a 6-digit verification code. After verifying, you will import your guest CSV to set up the hall.
              </p>

              <label className="block">
                <span className="font-semibold text-stone-700">Organizer Email (Gmail)</span>
                <div className="relative mt-1">
                  <Mail className="w-4 h-4 text-stone-400 absolute left-3 top-2.5" />
                  <input
                    type="email"
                    required
                    value={organizerEmail}
                    onChange={(e) => setOrganizerEmail(e.target.value)}
                    className="w-full rounded-lg border border-stone-300 bg-white pl-9 pr-3 py-2 text-xs"
                    placeholder="sudharraj2205@gmail.com"
                  />
                </div>
              </label>

              {err && (
                <div className="rounded-lg bg-rose-50 border border-rose-200 px-3 py-2 text-rose-800">
                  {err}
                </div>
              )}

              <button
                type="submit"
                disabled={busy}
                className="w-full inline-flex items-center justify-center gap-2 rounded-xl bg-[#4A1221] hover:bg-[#61182C] text-amber-100 px-4 py-2.5 text-xs font-semibold transition disabled:opacity-50"
              >
                <KeyRound className="w-4 h-4 text-amber-300" />
                {busy ? "Sending Code..." : "Send Verification Code (OTP)"}
              </button>
            </form>
          ) : (
            <form onSubmit={handleVerifyOtp} className="space-y-4">
              <div className="rounded-xl border border-[#E5D4B3] bg-white p-3 space-y-1">
                <div className="text-stone-700">
                  Verification code requested for <strong>{organizerEmail}</strong>
                  {transport && transport !== "local_test" ? ` via ${transport.toUpperCase()}` : ""}.
                </div>
                {otpHint && (
                  <div className="rounded-lg bg-amber-50 border border-amber-300 px-2.5 py-1.5 text-[11px] text-amber-950 font-medium">
                    {otpHint}
                  </div>
                )}
              </div>

              <label className="block">
                <span className="font-semibold text-stone-700">6-Digit OTP Code</span>
                <input
                  type="text"
                  inputMode="numeric"
                  required
                  autoFocus
                  maxLength={6}
                  value={otpCode}
                  onChange={(e) => setOtpCode(e.target.value)}
                  className="mt-1 w-full rounded-lg border border-stone-300 bg-white px-3 py-2.5 text-center text-base font-bold tracking-[0.45em] text-[#3D0F1C]"
                  placeholder="000000"
                />
              </label>

              {err && (
                <div className="rounded-lg bg-rose-50 border border-rose-200 px-3 py-2 text-rose-800">
                  {err}
                </div>
              )}

              <button
                type="submit"
                disabled={busy || otpCode.trim().length < 4}
                className="w-full inline-flex items-center justify-center gap-2 rounded-xl bg-[#4A1221] hover:bg-[#61182C] text-amber-100 px-4 py-2.5 text-xs font-semibold transition disabled:opacity-50"
              >
                <ShieldCheck className="w-4 h-4 text-emerald-300" />
                {busy ? "Verifying OTP..." : "Verify OTP & Continue"}
              </button>

              <div className="flex items-center justify-between text-[11px]">
                <button
                  type="button"
                  onClick={() => {
                    setOtpStage("email");
                    setErr(null);
                  }}
                  className="text-stone-600 hover:text-[#4A1221] underline"
                >
                  Change email
                </button>
                <button
                  type="button"
                  disabled={busy}
                  onClick={(e) => void handleRequestOtp(e)}
                  className="inline-flex items-center gap-1 text-[#4A1221] font-semibold hover:underline"
                >
                  <RefreshCw className="w-3 h-3" />
                  Resend code
                </button>
              </div>
            </form>
          )}
        </div>
      </div>
    </div>
  );
};
