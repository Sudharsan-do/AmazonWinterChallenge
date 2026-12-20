import React, { useState } from "react";
import { LogIn, ShieldCheck } from "lucide-react";
import { saveSession, startCognitoLogin } from "../../auth/cognitoAuth";
import type { AuthConfig } from "../../types/wedding";
import { MarigoldIcon } from "../common/Icons";
import { WinterSnowfall } from "../common/WinterSnowfall";

interface OnboardingAuthGateProps {
  authConfig: AuthConfig | null;
  onAuthenticated: () => Promise<void>;
}

export const OnboardingAuthGate: React.FC<OnboardingAuthGateProps> = ({
  authConfig,
  onAuthenticated,
}) => {
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState<string | null>(null);

  const cognitoReady = Boolean(
    authConfig?.cognito_enabled && authConfig.cognito_domain && authConfig.app_client_id
  );

  const handleCognitoSignIn = async () => {
    if (!authConfig) return;
    setErr(null);
    setBusy(true);
    try {
      await startCognitoLogin(authConfig);
    } catch (ex) {
      setErr(ex instanceof Error ? ex.message : "Cognito login failed.");
      setBusy(false);
    }
  };

  const handleLocalDevEnter = async () => {
    setErr(null);
    setBusy(true);
    try {
      saveSession({
        mode: "local",
        email: "local-user@shaadi-solver",
      });
      await onAuthenticated();
    } catch (ex) {
      setErr(ex instanceof Error ? ex.message : "Failed to connect to local backend.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="relative min-h-screen bg-[#0D1829] text-[#2D1E17] flex items-center justify-center p-4 overflow-hidden">
      <WinterSnowfall mode="flurry" showAtmosphere />
      <div className="relative z-10 w-full max-w-md rounded-2xl border border-[#C9A96E]/70 bg-[#FAF5EB]/96 backdrop-blur-md shadow-[0_24px_60px_rgba(4,10,22,0.58)] overflow-hidden">
        <div className="bg-[#3D0F1C] px-6 py-4 text-amber-50 flex items-center justify-between border-b border-amber-400/30">
          <div className="flex items-center gap-2.5">
            <MarigoldIcon className="w-6 h-6 text-amber-300" />
            <div>
              <h1 className="font-display text-2xl font-bold text-amber-100">
                Shaadi Seating Solver
              </h1>
              <p className="text-[11px] text-amber-200/80">
                {cognitoReady
                  ? `Protected by Amazon Cognito (${authConfig?.region})`
                  : "Local Development Workspace"}
              </p>
            </div>
          </div>
          <ShieldCheck className="w-5 h-5 text-emerald-300" />
        </div>

        <div className="p-6 space-y-4 text-xs">
          {cognitoReady ? (
            <div className="space-y-4">
              <p className="text-stone-700 leading-relaxed">
                Sign in as the reception organizer with Amazon Cognito, then upload your guest CSV to set up your seating plan.
              </p>
              {err && (
                <div className="rounded-lg bg-rose-50 border border-rose-200 px-3 py-2 text-rose-800">
                  {err}
                </div>
              )}
              <button
                type="button"
                disabled={busy}
                onClick={() => void handleCognitoSignIn()}
                className="w-full inline-flex items-center justify-center gap-2 rounded-xl bg-[#4A1221] hover:bg-[#61182C] text-amber-100 px-4 py-2.5 text-xs font-semibold transition disabled:opacity-50"
              >
                <LogIn className="w-4 h-4 text-amber-300" />
                {busy ? "Redirecting to Cognito..." : "Sign In with Amazon Cognito"}
              </button>
            </div>
          ) : (
            <div className="space-y-4">
              <p className="text-stone-700 leading-relaxed">
                Amazon Cognito is not configured in this local environment. Continue into the local organizer workspace to test seating, emails, and the AI copilot.
              </p>
              {err && (
                <div className="rounded-lg bg-rose-50 border border-rose-200 px-3 py-2 text-rose-800">
                  {err}
                </div>
              )}
              <button
                type="button"
                disabled={busy || !authConfig}
                onClick={() => void handleLocalDevEnter()}
                className="w-full inline-flex items-center justify-center gap-2 rounded-xl bg-[#4A1221] hover:bg-[#61182C] text-amber-100 px-4 py-2.5 text-xs font-semibold transition disabled:opacity-50"
              >
                <LogIn className="w-4 h-4 text-amber-300" />
                {busy ? "Opening Workspace..." : "Continue in Local Dev Mode"}
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
