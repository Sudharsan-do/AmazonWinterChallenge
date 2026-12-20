import React, { useEffect, useRef, useState } from "react";
import jsQR from "jsqr";
import { Camera, CheckCircle2, QrCode, ShieldAlert, ShieldCheck, Upload, X } from "lucide-react";
import { api } from "../../api/client";
import type { QrVerifyResponse } from "../../types/wedding";

interface AdminQrScannerModalProps {
  onClose: () => void;
  onVerifiedAndUpdated: () => Promise<void>;
}

export const AdminQrScannerModal: React.FC<AdminQrScannerModalProps> = ({
  onClose,
  onVerifiedAndUpdated,
}) => {
  const videoRef = useRef<HTMLVideoElement | null>(null);
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const fileRef = useRef<HTMLInputElement | null>(null);
  const streamRef = useRef<MediaStream | null>(null);
  const mountedRef = useRef(true);

  const [cameraActive, setCameraActive] = useState(false);
  const [cameraError, setCameraError] = useState<string | null>(null);
  const [manualToken, setManualToken] = useState("");
  const [result, setResult] = useState<QrVerifyResponse | null>(null);
  const [busy, setBusy] = useState(false);
  const verifyingRef = useRef(false);

  const stopCamera = () => {
    streamRef.current?.getTracks().forEach((t) => t.stop());
    streamRef.current = null;
    if (videoRef.current) {
      const attached = videoRef.current.srcObject as MediaStream | null;
      attached?.getTracks().forEach((t) => t.stop());
      videoRef.current.srcObject = null;
    }
    setCameraActive(false);
  };

  useEffect(() => {
    mountedRef.current = true;
    return () => {
      mountedRef.current = false;
      streamRef.current?.getTracks().forEach((t) => t.stop());
      streamRef.current = null;
      if (videoRef.current) videoRef.current.srcObject = null;
    };
  }, []);

  const verifyScannedToken = async (rawToken: string) => {
    const clean = rawToken.trim();
    if (!clean || verifyingRef.current) return;
    verifyingRef.current = true;
    setBusy(true);
    try {
      const res = await api.verifyQrPass(clean, true);
      setResult(res);
      if (res.authorized) {
        stopCamera();
        await onVerifiedAndUpdated();
      }
    } catch (err) {
      setResult({
        authorized: false,
        reason: err instanceof Error ? err.message : "Verification request failed.",
      });
    } finally {
      setBusy(false);
      verifyingRef.current = false;
    }
  };

  const startCamera = async () => {
    setCameraError(null);
    setResult(null);
    if (!navigator.mediaDevices?.getUserMedia) {
      setCameraError("Camera access is not available in this browser context. Upload a QR image or paste token below.");
      return;
    }
    try {
      stopCamera();
      const stream = await navigator.mediaDevices.getUserMedia({
        video: { facingMode: { ideal: "environment" } },
      });
      if (!mountedRef.current) {
        stream.getTracks().forEach((t) => t.stop());
        return;
      }
      streamRef.current = stream;
      setCameraActive(true);
    } catch (err) {
      setCameraError(
        err instanceof Error
          ? `Camera permission denied/unavailable: ${err.message}`
          : "Unable to start camera."
      );
    }
  };

  useEffect(() => {
    if (!cameraActive) return;
    const video = videoRef.current;
    const stream = streamRef.current;
    let rafId = 0;
    let cancelled = false;

    const tick = () => {
      if (cancelled) return;
      const vid = videoRef.current;
      const canvas = canvasRef.current;
      if (
        vid &&
        canvas &&
        vid.readyState >= vid.HAVE_ENOUGH_DATA &&
        vid.videoWidth > 0 &&
        vid.videoHeight > 0 &&
        !verifyingRef.current
      ) {
        canvas.width = vid.videoWidth;
        canvas.height = vid.videoHeight;
        const ctx = canvas.getContext("2d", { willReadFrequently: true });
        if (ctx) {
          ctx.drawImage(vid, 0, 0, canvas.width, canvas.height);
          const imgData = ctx.getImageData(0, 0, canvas.width, canvas.height);
          const code = jsQR(imgData.data, imgData.width, imgData.height);
          if (code?.data) {
            void verifyScannedToken(code.data);
            return;
          }
        }
      }
      rafId = requestAnimationFrame(tick);
    };

    const attachAndPlay = async () => {
      if (!video || !stream) {
        setCameraError("Unable to initialize camera preview element.");
        stopCamera();
        return;
      }
      try {
        video.srcObject = stream;
        await video.play();
        if (!cancelled) {
          rafId = requestAnimationFrame(tick);
        }
      } catch (err) {
        if (!cancelled) {
          setCameraError(
            err instanceof Error
              ? `Camera stream started, but video playback failed: ${err.message}`
              : "Unable to play camera stream."
          );
          stopCamera();
        }
      }
    };

    void attachAndPlay();

    return () => {
      cancelled = true;
      cancelAnimationFrame(rafId);
    };
  }, [cameraActive]);

  const handleImageUpload = async (file: File) => {
    setCameraError(null);
    setResult(null);
    const img = new Image();
    const url = URL.createObjectURL(file);
    img.onload = () => {
      try {
        const canvas = document.createElement("canvas");
        canvas.width = img.width;
        canvas.height = img.height;
        const ctx = canvas.getContext("2d");
        if (!ctx) return;
        ctx.drawImage(img, 0, 0);
        const imgData = ctx.getImageData(0, 0, canvas.width, canvas.height);
        const decoded = jsQR(imgData.data, imgData.width, imgData.height);
        if (!decoded?.data) {
          setCameraError("No QR code detected in that image.");
          return;
        }
        void verifyScannedToken(decoded.data);
      } finally {
        URL.revokeObjectURL(url);
      }
    };
    img.src = url;
  };

  return (
    <div className="fixed inset-0 z-50 bg-[#0A1424]/75 backdrop-blur-sm flex items-center justify-center p-4">
      <div className="w-full max-w-xl bg-[#FAF5EB] rounded-2xl border border-[#C9A96E]/60 shadow-2xl overflow-hidden text-xs">
        <div className="bg-[#3D0F1C] px-5 py-3.5 text-amber-50 flex items-center justify-between border-b border-amber-400/30">
          <div className="flex items-center gap-2">
            <QrCode className="w-5 h-5 text-amber-300" />
            <div>
              <h2 className="font-display text-xl font-bold text-amber-100">
                Admin QR Entrance Scanner
              </h2>
              <p className="text-[11px] text-amber-200/80">
                Scans a guest&apos;s QR token, confirms their RSVP status, and auto-seats them if needed.
              </p>
            </div>
          </div>
          <button
            type="button"
            onClick={() => {
              stopCamera();
              onClose();
            }}
            className="p-1.5 rounded-lg text-amber-200 hover:bg-white/10"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        <div className="p-5 space-y-4">
          <div className="flex flex-wrap items-center gap-2">
            {!cameraActive ? (
              <button
                type="button"
                onClick={() => void startCamera()}
                className="inline-flex items-center gap-1.5 rounded-xl bg-[#4A1221] hover:bg-[#61182C] text-amber-100 px-3.5 py-2 font-semibold"
              >
                <Camera className="w-4 h-4 text-amber-300" />
                Start Camera Scanner
              </button>
            ) : (
              <button
                type="button"
                onClick={stopCamera}
                className="inline-flex items-center gap-1.5 rounded-xl bg-rose-700 text-white px-3.5 py-2 font-semibold"
              >
                Stop Camera
              </button>
            )}

            <button
              type="button"
              onClick={() => fileRef.current?.click()}
              className="inline-flex items-center gap-1.5 rounded-xl border border-stone-300 bg-white hover:bg-stone-50 px-3.5 py-2 font-semibold text-stone-700"
            >
              <Upload className="w-4 h-4 text-[#B45309]" />
              Scan QR Image File
            </button>
            <input
              ref={fileRef}
              type="file"
              accept="image/*"
              className="hidden"
              onChange={(e) => {
                const f = e.target.files?.[0];
                if (f) void handleImageUpload(f);
                e.target.value = "";
              }}
            />
          </div>

          {cameraActive && (
            <div className="rounded-xl overflow-hidden border-2 border-[#C9A96E] bg-black relative">
              <video ref={videoRef} className="w-full max-h-64 object-cover" autoPlay muted playsInline />
              <canvas ref={canvasRef} className="hidden" />
            </div>
          )}

          {cameraError && (
            <div className="rounded-xl bg-amber-50 border border-amber-300 px-3 py-2 text-amber-950">
              {cameraError}
            </div>
          )}

          <form
            onSubmit={(e) => {
              e.preventDefault();
              void verifyScannedToken(manualToken);
            }}
            className="space-y-2 pt-1 border-t border-amber-900/10"
          >
            <label className="block">
              <span className="font-semibold text-stone-700">
                Or Paste Scanned QR / Token Payload
              </span>
              <div className="mt-1 flex gap-2">
                <input
                  type="text"
                  value={manualToken}
                  onChange={(e) => setManualToken(e.target.value)}
                  placeholder="Paste QR token or URL..."
                  className="flex-1 rounded-xl border border-stone-300 bg-white px-3 py-2 font-mono text-[11px]"
                />
                <button
                  type="submit"
                  disabled={busy || !manualToken.trim()}
                  className="inline-flex items-center gap-1.5 rounded-xl bg-emerald-700 hover:bg-emerald-800 disabled:opacity-50 text-white px-4 py-2 font-semibold"
                >
                  <CheckCircle2 className="w-4 h-4" />
                  Verify &amp; Confirm
                </button>
              </div>
            </label>
          </form>

          {result && (
            <div
              className={`rounded-xl border p-4 flex items-start gap-3 ${
                result.authorized
                  ? "bg-emerald-50 border-emerald-300 text-emerald-950"
                  : "bg-rose-50 border-rose-300 text-rose-950"
              }`}
            >
              {result.authorized ? (
                <ShieldCheck className="w-6 h-6 text-emerald-600 shrink-0" />
              ) : (
                <ShieldAlert className="w-6 h-6 text-rose-600 shrink-0" />
              )}
              <div>
                <div className="font-bold text-sm">
                  {result.authorized ? "ENTRY AUTHORIZED & CONFIRMED" : "QR SCAN REJECTED"}
                </div>
                <div className="mt-0.5">{result.reason}</div>
                {result.guest_name && (
                  <div className="mt-1 text-[11px]">
                    Guest: <strong>{result.guest_name}</strong> ({result.guest_id}) ·{" "}
                    {result.group || "Individual"} · Status: <strong>{result.rsvp_status}</strong>
                    {result.auto_seated ? " · Seated automatically" : ""}
                  </div>
                )}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
