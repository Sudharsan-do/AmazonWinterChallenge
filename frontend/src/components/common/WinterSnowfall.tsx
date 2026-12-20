import React, { useMemo } from "react";

export type SnowIntensity = "off" | "gentle" | "flurry" | "blizzard";

interface WinterSnowfallProps {
  mode?: SnowIntensity;
  reducedMotion?: boolean;
  /** Render deep winter night sky glow, subtle aurora ribbon, and twinkling stars behind modals/cards */
  showAtmosphere?: boolean;
  /** Mask out the center banquet hall area so tables and guest names stay completely clear */
  clearCenter?: boolean;
  /** Optional className for container positioning (defaults to fixed inset-0) */
  className?: string;
}

interface FlakeSpec {
  id: number;
  leftPct: number;
  size: number;
  durSec: number;
  delaySec: number;
  swayPx: number;
  driftPx: number;
  opacity: number;
  variant: "a" | "b";
  kind: "dot" | "bokeh" | "crystal";
  blurPx: number;
}

const MODE_COUNTS: Record<
  Exclude<SnowIntensity, "off">,
  { far: number; mid: number; bokeh: number; crystals: number; speedMult: number; swayMult: number }
> = {
  gentle: { far: 22, mid: 12, bokeh: 3, crystals: 3, speedMult: 1.2, swayMult: 0.8 },
  flurry: { far: 48, mid: 28, bokeh: 7, crystals: 7, speedMult: 0.96, swayMult: 1.05 },
  blizzard: { far: 96, mid: 56, bokeh: 12, crystals: 14, speedMult: 0.62, swayMult: 1.5 },
};

const STARS = Array.from({ length: 42 }, (_, i) => {
  const x = ((i * 0.61803398875 + 0.13) % 1) * 100;
  const y = ((i * 0.38196601125 + 0.05) % 1) * 68;
  return {
    id: i,
    left: `${x.toFixed(2)}%`,
    top: `${y.toFixed(2)}%`,
    size: 1.4 + (i % 3) * 0.85,
    dur: `${(3.2 + (i % 5) * 0.9).toFixed(2)}s`,
    delay: `${-((i * 1.17) % 6).toFixed(2)}s`,
  };
});

/** Deterministic golden-ratio flake distribution so snowfall fills evenly with zero clusters */
function buildFlakes(mode: Exclude<SnowIntensity, "off">, subtleCenter: boolean): FlakeSpec[] {
  const cfg = MODE_COUNTS[mode];
  const flakes: FlakeSpec[] = [];
  let id = 0;

  const pushOuterBiasedLeft = (seed: number, biasToEdges: boolean): number => {
    const u = (seed * 0.61803398875 + 0.07) % 1;
    if (!biasToEdges) return u * 104 - 2;
    // Gently steer big foreground flakes toward left/right flanks so center table names stay crisp
    if (u < 0.5) return u * 0.68 * 100;
    return 66 + (u - 0.5) * 0.68 * 100;
  };

  for (let i = 0; i < cfg.far; i++) {
    const seed = i + 1;
    flakes.push({
      id: id++,
      leftPct: ((seed * 0.7548776662 + 0.03) % 1) * 104 - 2,
      size: 1.8 + (i % 3) * 0.75,
      durSec: (15 + (i % 6) * 2.4) * cfg.speedMult,
      delaySec: -((seed * 2.37) % 24),
      swayPx: (12 + (i % 4) * 5) * cfg.swayMult,
      driftPx: (16 + (i % 5) * 7) * cfg.swayMult,
      opacity: (subtleCenter ? 0.32 : 0.42) + (i % 3) * 0.08,
      variant: i % 2 === 0 ? "a" : "b",
      kind: "dot",
      blurPx: 0,
    });
  }

  for (let i = 0; i < cfg.mid; i++) {
    const seed = i + 211;
    const isBlizzard = mode === "blizzard";
    flakes.push({
      id: id++,
      leftPct: pushOuterBiasedLeft(seed, false),
      size: 3.1 + (i % 4) * 0.9,
      durSec: (9.5 + (i % 5) * 1.9) * cfg.speedMult,
      delaySec: -((seed * 1.91) % 18),
      swayPx: (20 + (i % 5) * 6) * cfg.swayMult,
      driftPx: (isBlizzard ? 78 : 28) + (i % 4) * 9,
      opacity: (subtleCenter ? 0.46 : 0.62) + (i % 3) * 0.1,
      variant: i % 2 === 0 ? "a" : "b",
      kind: "dot",
      blurPx: 0,
    });
  }

  for (let i = 0; i < cfg.bokeh; i++) {
    const seed = i + 503;
    flakes.push({
      id: id++,
      leftPct: pushOuterBiasedLeft(seed, subtleCenter),
      size: 7.5 + (i % 3) * 2.8,
      durSec: (7.5 + (i % 4) * 1.6) * cfg.speedMult,
      delaySec: -((seed * 2.13) % 15),
      swayPx: (28 + (i % 3) * 10) * cfg.swayMult,
      driftPx: (mode === "blizzard" ? 95 : 36) + (i % 3) * 11,
      opacity: (subtleCenter ? 0.28 : 0.36) + (i % 2) * 0.1,
      variant: i % 2 === 0 ? "a" : "b",
      kind: "bokeh",
      blurPx: 1.1,
    });
  }

  for (let i = 0; i < cfg.crystals; i++) {
    const seed = i + 809;
    flakes.push({
      id: id++,
      leftPct: pushOuterBiasedLeft(seed, subtleCenter),
      size: 9 + (i % 4) * 2.6,
      durSec: (11 + (i % 5) * 2.1) * cfg.speedMult,
      delaySec: -((seed * 2.71) % 20),
      swayPx: (24 + (i % 4) * 8) * cfg.swayMult,
      driftPx: (mode === "blizzard" ? 84 : 26) + (i % 4) * 8,
      opacity: subtleCenter ? 0.56 : 0.72,
      variant: i % 2 === 0 ? "b" : "a",
      kind: "crystal",
      blurPx: 0,
    });
  }

  return flakes;
}

const CrystalFlakeSvg: React.FC<{ size: number }> = ({ size }) => (
  <svg
    width={size}
    height={size}
    viewBox="0 0 24 24"
    fill="none"
    stroke="currentColor"
    strokeWidth="1.5"
    strokeLinecap="round"
    className="text-sky-50"
    style={{ filter: "drop-shadow(0 0 4px rgba(186, 230, 253, 0.75))" }}
  >
    <line x1="12" y1="2" x2="12" y2="22" />
    <line x1="3.34" y1="7" x2="20.66" y2="17" />
    <line x1="20.66" y1="7" x2="3.34" y2="17" />
    <path d="M9.5 4.8L12 7.2L14.5 4.8M9.5 19.2L12 16.8L14.5 19.2" />
    <path d="M4.6 10.6L7.6 10.2L7.2 7.2M19.4 13.4L16.4 13.8L16.8 16.8" />
    <path d="M16.8 7.2L16.4 10.2L19.4 10.6M7.2 16.8L7.6 13.8L4.6 13.4" />
  </svg>
);

export const WinterSnowfall: React.FC<WinterSnowfallProps> = ({
  mode = "flurry",
  reducedMotion = false,
  showAtmosphere = false,
  clearCenter = false,
  className = "pointer-events-none fixed inset-0 overflow-hidden",
}) => {
  const flakes = useMemo(
    () => (mode === "off" ? [] : buildFlakes(mode, clearCenter)),
    [mode, clearCenter]
  );

  return (
    <div
      aria-hidden="true"
      className={`${className} select-none ${reducedMotion ? "reduced-motion" : ""}`}
    >
      {showAtmosphere && (
        <>
          {/* Deep moonlit winter gradient sky */}
          <div
            className="absolute inset-0"
            style={{
              background:
                "radial-gradient(ellipse 85% 60% at 50% 18%, #1C3559 0%, #10213A 48%, #08111F 100%)",
            }}
          />
          {/* Soft winter aurora / frost ribbon */}
          <div
            className="anim-aurora absolute -top-24 -left-1/4 w-[150%] h-[58%] blur-3xl"
            style={{
              background:
                "linear-gradient(112deg, transparent 15%, rgba(56, 189, 248, 0.16) 35%, rgba(167, 243, 208, 0.12) 52%, rgba(253, 224, 71, 0.08) 68%, transparent 86%)",
            }}
          />
          {/* Subtle warm golden horizon glow matching Shaadi candlelight */}
          <div
            className="absolute -bottom-32 left-1/2 -translate-x-1/2 w-[90%] h-72 blur-3xl opacity-25"
            style={{
              background:
                "radial-gradient(ellipse at center, rgba(245, 158, 11, 0.45) 0%, rgba(127, 29, 58, 0.18) 50%, transparent 78%)",
            }}
          />
          {/* Crisp twinkling stars */}
          {STARS.map((star) => (
            <span
              key={star.id}
              className="anim-twinkle absolute rounded-full bg-sky-100"
              style={
                {
                  left: star.left,
                  top: star.top,
                  width: `${star.size}px`,
                  height: `${star.size}px`,
                  boxShadow: "0 0 6px rgba(224, 242, 254, 0.7)",
                  "--twinkle-dur": star.dur,
                  "--twinkle-delay": star.delay,
                } as React.CSSProperties
              }
            />
          ))}
        </>
      )}

      {/* Subtle icy corner vignette framing the winter scene */}
      {clearCenter && (
        <div
          className="absolute inset-0"
          style={{
            boxShadow: "inset 0 0 110px rgba(125, 211, 252, 0.14), inset 0 0 42px rgba(7, 15, 29, 0.42)",
          }}
        />
      )}

      {/* Multi-depth GPU-composited snowfall (clearCenter masks out the banquet hall so tables stay sharp!) */}
      {!reducedMotion && mode !== "off" && (
        <div
          className="absolute inset-0"
          style={
            clearCenter
              ? {
                  WebkitMaskImage:
                    "radial-gradient(ellipse 46% 44% at 50% 50%, transparent 0%, transparent 62%, rgba(0,0,0,0.45) 82%, rgba(0,0,0,1) 100%)",
                  maskImage:
                    "radial-gradient(ellipse 46% 44% at 50% 50%, transparent 0%, transparent 62%, rgba(0,0,0,0.45) 82%, rgba(0,0,0,1) 100%)",
                }
              : undefined
          }
        >
          {flakes.map((f) => (
            <span
              key={f.id}
              className={f.variant === "a" ? "anim-winter-a absolute -top-6" : "anim-winter-b absolute -top-6"}
              style={
                {
                  left: `${f.leftPct.toFixed(2)}%`,
                  width: `${f.size.toFixed(1)}px`,
                  height: `${f.size.toFixed(1)}px`,
                  opacity: f.opacity,
                  "--flake-dur": `${f.durSec.toFixed(2)}s`,
                  "--flake-delay": `${f.delaySec.toFixed(2)}s`,
                  "--flake-sway": `${f.swayPx.toFixed(1)}px`,
                  "--flake-drift": `${f.driftPx.toFixed(1)}px`,
                  "--flake-op": f.opacity.toFixed(2),
                } as React.CSSProperties
              }
            >
              {f.kind === "crystal" ? (
                <CrystalFlakeSvg size={f.size} />
              ) : f.kind === "bokeh" ? (
                <span
                  className="block w-full h-full rounded-full"
                  style={{
                    background:
                      "radial-gradient(circle, rgba(255,255,255,0.92) 0%, rgba(224,242,254,0.5) 55%, rgba(186,230,253,0) 100%)",
                    filter: `blur(${f.blurPx}px)`,
                  }}
                />
              ) : (
                <span
                  className="block w-full h-full rounded-full bg-white"
                  style={{
                    boxShadow: f.size > 3.4 ? "0 0 5px rgba(224, 242, 254, 0.72)" : undefined,
                  }}
                />
              )}
            </span>
          ))}
        </div>
      )}
    </div>
  );
};
