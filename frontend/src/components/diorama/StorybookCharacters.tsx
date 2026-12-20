import React from "react";

export interface CharacterStyle {
  topColor: string;
  bottomColor: string;
  accentColor: string;
  skinColor: string;
  hairColor: string;
  shoeColor: string;
  isSaree: boolean;
  hasTurban: boolean;
  turbanColor: string;
  hasBeard: boolean;
  hasGlasses: boolean;
  hasPonytail: boolean;
  hasBunFlower: boolean;
  isChild: boolean;
  isServer?: boolean;
  prop?: "none" | "teacup" | "purse" | "tray";
}

const SKIN_TONES = ["#F3C5A2", "#E6B28B", "#D1966F", "#F1C29D", "#9F6B4B", "#C68863"];
const HAIR_COLORS = ["#1C1917", "#2B211B", "#3B2A20", "#4A3525", "#CBD5E1"];
const TOP_COLORS = [
  "#D9383A", // festive sindoor red
  "#0F766E", // emerald teal
  "#D97706", // saffron amber
  "#6D28D9", // royal violet
  "#DB2777", // rani pink
  "#2563EB", // cobalt blue
  "#059669", // jade green
  "#EA580C", // marigold orange
  "#881337", // deep maroon
  "#EAB308", // mustard gold
];
const BOTTOM_COLORS = [
  "#1E293B",
  "#334155",
  "#475569",
  "#9B2C3E",
  "#78350F",
  "#1E3A8A",
  "#F3E5CE",
  "#9D174D",
];
const TURBAN_COLORS = ["#E11D48", "#F59E0B", "#0284C7", "#7C3AED", "#EA580C"];

function hashSeed(key: string): number {
  let h = 0;
  for (let i = 0; i < key.length; i++) {
    h = (h * 33 + key.charCodeAt(i)) >>> 0;
  }
  return h;
}

export function deriveCharacterStyle(
  key: string,
  options?: {
    overrideColor?: string;
    isElder?: boolean;
    isChild?: boolean;
    isServer?: boolean;
    prop?: "none" | "teacup" | "purse" | "tray";
  }
): CharacterStyle {
  const h = hashSeed(key);
  const isSaree = !options?.isServer && h % 2 === 0;
  const topColor = options?.isServer
    ? "#FFFDF7"
    : options?.overrideColor ?? TOP_COLORS[h % TOP_COLORS.length];
  const bottomColor = options?.isServer
    ? "#1E293B"
    : isSaree
    ? topColor
    : BOTTOM_COLORS[(h >> 3) % BOTTOM_COLORS.length];
  const hairColor = options?.isElder
    ? "#CBD5E1"
    : HAIR_COLORS[h % (HAIR_COLORS.length - 1)];

  return {
    topColor,
    bottomColor,
    accentColor: options?.isServer ? "#881337" : h % 3 === 0 ? "#FBBF24" : "#FDE68A",
    skinColor: SKIN_TONES[h % SKIN_TONES.length],
    hairColor,
    shoeColor: "#18181B",
    isSaree,
    hasTurban: !options?.isServer && !isSaree && h % 6 === 1,
    turbanColor: TURBAN_COLORS[(h >> 2) % TURBAN_COLORS.length],
    hasBeard: !options?.isServer && !isSaree && !options?.isChild && h % 4 === 2,
    hasGlasses: Boolean(options?.isElder) || (!options?.isChild && h % 9 === 0),
    hasPonytail: isSaree && h % 4 === 0,
    hasBunFlower: isSaree && h % 4 === 2,
    isChild: Boolean(options?.isChild),
    isServer: options?.isServer,
    prop: options?.isServer
      ? "tray"
      : options?.prop ?? (h % 8 === 1 ? "teacup" : h % 11 === 3 ? "purse" : "none"),
  };
}

interface CharacterSpriteProps {
  styleInfo: CharacterStyle;
  scale?: number;
  facing?: "left" | "right";
  pose?: "stand" | "walk" | "sit-front" | "sit-back" | "sit-side";
  walkPhase?: number;
  laughing?: boolean;
  wheelchair?: boolean;
  highlight?: boolean;
}

const INK = "#15181E";

/**
 * Clean editorial 2D human illustrations inspired by Google Search Playground:
 * slender human proportions (~30u tall), clean tapered clothing, crisp ink lines,
 * balanced facial features, and natural seated/walking postures.
 */
export const CharacterSprite: React.FC<CharacterSpriteProps> = ({
  styleInfo,
  scale = 1,
  facing = "right",
  pose = "stand",
  walkPhase = 0,
  laughing = false,
  wheelchair = false,
  highlight = false,
}) => {
  const s = (styleInfo.isChild ? 0.8 : 1) * scale;
  const flip = facing === "left" ? -1 : 1;

  const isWalking = pose === "walk";
  const stride = isWalking ? Math.sin(walkPhase) : 0;
  const frontLegDx = stride * 4.8;
  const backLegDx = -stride * 4.8;
  const frontLift = isWalking ? Math.max(0, stride) * 2.0 : 0;
  const backLift = isWalking ? Math.max(0, -stride) * 2.0 : 0;
  const strideBounce = isWalking ? -Math.abs(stride) * 1.2 : 0;
  const armSwing = stride * 4.0;

  const renderHead = (headY: number, view: "front" | "side" | "back" = "side") => {
    const isBack = view === "back";
    const isFront = view === "front";
    const eyeLeft = isFront ? -1.05 : 0.35;
    const eyeRight = isFront ? 1.05 : 1.95;
    const mouthCx = isFront ? 0 : 1.15;

    return (
      <g transform={`translate(0, ${headY})`}>
        {/* Neck */}
        <path
          d="M -1.1 2.4 L -1.1 5.0 L 1.1 5.0 L 1.1 2.4 Z"
          fill={styleInfo.skinColor}
          stroke={INK}
          strokeWidth="0.75"
        />

        {/* Back hair silhouette for long hair / ponytail */}
        {styleInfo.isSaree && !isBack && (
          <path
            d={
              isFront
                ? "M -3.2 -0.5 Q -3.9 2.6 -2.6 4.4 L 2.6 4.4 Q 3.9 2.6 3.2 -0.5 Z"
                : "M -3.0 -0.8 Q -4.6 1.5 -3.4 4.8 L 0.5 3.6 Z"
            }
            fill={styleInfo.hairColor}
            stroke={INK}
            strokeWidth="0.85"
          />
        )}
        {styleInfo.hasPonytail && !isFront && !isBack && (
          <path
            d="M -2.8 -1.2 Q -5.8 0.2 -4.8 4.2 Q -3.4 3.2 -2.6 0.8 Z"
            fill={styleInfo.hairColor}
            stroke={INK}
            strokeWidth="0.85"
          />
        )}

        {/* Head oval */}
        <ellipse
          cx={0}
          cy={0}
          rx={3.05}
          ry={3.4}
          fill={styleInfo.skinColor}
          stroke={INK}
          strokeWidth="1.05"
        />

        {isBack ? (
          styleInfo.hasTurban ? (
            <g>
              <path
                d="M -3.6 -0.4 Q -3.8 -4.8 0 -5.0 Q 3.8 -4.8 3.6 -0.4 Q 0 1.0 -3.6 -0.4 Z"
                fill={styleInfo.turbanColor}
                stroke={INK}
                strokeWidth="1.05"
              />
              <path d="M -2.7 -2.1 Q 0 -3.6 2.7 -2.1" fill="none" stroke="#FDE68A" strokeWidth="0.9" />
            </g>
          ) : (
            <g>
              <ellipse cx={0} cy={-0.3} rx={3.25} ry={3.45} fill={styleInfo.hairColor} stroke={INK} strokeWidth="1.0" />
              {styleInfo.hasBunFlower && (
                <>
                  <circle cx={0} cy={2.1} r={1.65} fill={styleInfo.hairColor} stroke={INK} strokeWidth="0.85" />
                  <circle cx={1.1} cy={2.0} r={1.0} fill="#F59E0B" />
                  <circle cx={-0.6} cy={2.4} r={0.75} fill="#FEF3C7" />
                </>
              )}
            </g>
          )
        ) : (
          <>
            {/* Sculpted Crown Hair or Turban with Kalgi Plume */}
            {styleInfo.hasTurban ? (
              <g>
                <path
                  d="M -3.5 -1.0 Q -3.7 -5.0 0 -5.2 Q 3.7 -5.0 3.5 -1.0 Q 0 -2.1 -3.5 -1.0 Z"
                  fill={styleInfo.turbanColor}
                  stroke={INK}
                  strokeWidth="1.05"
                />
                <path d="M -2.7 -2.3 Q 0 -3.6 2.7 -2.3" fill="none" stroke="#FDE68A" strokeWidth="0.95" />
                <path d="M -2.1 -3.5 Q 0 -4.5 2.1 -3.5" fill="none" stroke="#F59E0B" strokeWidth="0.7" />
                <path d={`M ${isFront ? 0.2 : 1.4} -4.1 Q ${isFront ? 0.9 : 2.3} -6.5 ${isFront ? 1.5 : 3.0} -5.6`} fill="none" stroke="#FEF08A" strokeWidth="1.05" strokeLinecap="round" />
                <circle cx={isFront ? 0.1 : 1.4} cy={-3.9} r={0.9} fill="#FBBF24" stroke={INK} strokeWidth="0.45" />
              </g>
            ) : (
              <g>
                <path
                  d={
                    isFront
                      ? "M -3.2 -0.6 A 3.2 3.2 0 0 1 3.2 -0.6 Q 1.2 -2.2 0 -1.9 Q -1.2 -2.2 -3.2 -0.6 Z"
                      : "M -3.1 -0.6 A 3.15 3.15 0 0 1 3.1 -1.0 Q 0.9 -2.9 -1.4 -1.8 Q -2.3 -1.2 -3.1 -0.6 Z"
                  }
                  fill={styleInfo.hairColor}
                  stroke={INK}
                  strokeWidth="0.95"
                />
                {styleInfo.hasBunFlower && !isFront && (
                  <>
                    <circle cx={-2.9} cy={-1.5} r={1.45} fill={styleInfo.hairColor} stroke={INK} strokeWidth="0.85" />
                    <circle cx={-3.0} cy={-2.4} r={0.95} fill="#F59E0B" />
                  </>
                )}
              </g>
            )}

            {/* Eyebrows + Crisp Eyes + Warm Cheek Blush + Bindi/Jhumka */}
            <path
              d={`M ${eyeLeft - 0.55} -0.95 Q ${eyeLeft} -1.25 ${eyeLeft + 0.55} -0.95`}
              fill="none"
              stroke={INK}
              strokeWidth="0.5"
              strokeLinecap="round"
            />
            <path
              d={`M ${eyeRight - 0.55} -0.95 Q ${eyeRight} -1.25 ${eyeRight + 0.55} -0.95`}
              fill="none"
              stroke={INK}
              strokeWidth="0.5"
              strokeLinecap="round"
            />
            <circle cx={eyeLeft} cy={-0.15} r={0.55} fill={INK} />
            <circle cx={eyeRight} cy={-0.15} r={0.55} fill={INK} />
            <circle cx={eyeLeft - 0.14} cy={-0.3} r={0.16} fill="#FFFFFF" />
            <circle cx={eyeRight - 0.14} cy={-0.3} r={0.16} fill="#FFFFFF" />

            {/* Subtle warm blush & nose dot */}
            <circle cx={isFront ? -1.65 : -0.35} cy={0.85} r={0.65} fill="#FB7185" opacity="0.28" />
            <circle cx={isFront ? 1.65 : 2.35} cy={0.85} r={0.65} fill="#FB7185" opacity="0.28" />
            {styleInfo.isSaree && !styleInfo.isChild && (
              <>
                <circle cx={isFront ? 0 : 1.25} cy={-1.15} r={0.42} fill="#DC2626" />
                <circle cx={isFront ? -2.85 : -1.8} cy={1.6} r={0.62} fill="#FBBF24" stroke={INK} strokeWidth="0.35" />
                {isFront && <circle cx={2.85} cy={1.6} r={0.62} fill="#FBBF24" stroke={INK} strokeWidth="0.35" />}
              </>
            )}

            {/* Subtle delicate spectacles */}
            {styleInfo.hasGlasses && (
              <g fill="none" stroke={INK} strokeWidth="0.45">
                <circle cx={eyeLeft} cy={-0.15} r={0.8} />
                <circle cx={eyeRight} cy={-0.15} r={0.8} />
                <line x1={eyeLeft + 0.8} y1={-0.15} x2={eyeRight - 0.8} y2={-0.15} />
              </g>
            )}

            {/* Neat beard/mustache trim */}
            {styleInfo.hasBeard && (
              <path
                d={
                  isFront
                    ? "M -1.8 1.2 Q 0 3.3 1.8 1.2 Q 0 1.8 -1.8 1.2 Z"
                    : "M -0.5 1.3 Q 1.1 3.2 2.5 1.1 Q 1.2 1.7 -0.5 1.3 Z"
                }
                fill={styleInfo.hairColor}
                stroke={INK}
                strokeWidth="0.5"
              />
            )}

            {/* Subtle smile */}
            {laughing ? (
              <path
                d={`M ${mouthCx - 0.75} 1.0 Q ${mouthCx} 2.2 ${mouthCx + 0.75} 1.0 Z`}
                fill="#B91C1C"
                stroke={INK}
                strokeWidth="0.45"
              />
            ) : (
              <path
                d={`M ${mouthCx - 0.65} 1.15 Q ${mouthCx} 1.75 ${mouthCx + 0.65} 1.15`}
                fill="none"
                stroke={INK}
                strokeWidth="0.55"
                strokeLinecap="round"
              />
            )}
          </>
        )}
      </g>
    );
  };

  // Helper to draw clean outlined sleeved arm (dark ink stroke + colored sleeve + hand)
  const renderArm = (pathD: string, handX: number, handY: number, strokeW = 2.6) => (
    <g>
      <path
        d={pathD}
        fill="none"
        stroke={INK}
        strokeWidth={strokeW + 1.15}
        strokeLinecap="round"
        strokeLinejoin="round"
      />
      <path
        d={pathD}
        fill="none"
        stroke={styleInfo.topColor}
        strokeWidth={strokeW}
        strokeLinecap="round"
        strokeLinejoin="round"
      />
      <circle cx={handX} cy={handY} r={1.05} fill={styleInfo.skinColor} stroke={INK} strokeWidth="0.65" />
    </g>
  );

  // WHEELCHAIR POSE
  if (wheelchair) {
    return (
      <g transform={`scale(${s * flip}, ${s})`}>
        {highlight && <circle cx={0} cy={-13} r={13} fill="#F59E0B" opacity="0.36" />}
        <ellipse cx={0} cy={2} rx={8.5} ry={3.2} fill="#0F172A" opacity="0.2" />

        {/* Wheelchair Frame & Drive Wheel */}
        <circle cx={-3.2} cy={-3} r={5.0} fill="none" stroke="#0F766E" strokeWidth="1.6" />
        <circle cx={-3.2} cy={-3} r={1.5} fill="#0F766E" />
        <path d="M -4.8 -12.5 L -3.6 -4.2 L 3.8 -4.2 L 5.6 0.4" fill="none" stroke="#1E293B" strokeWidth="1.35" strokeLinecap="round" />

        {/* Outlined Seated Legs */}
        <path d="M -0.8 -5 L 4.2 -4.6 L 5.0 0" fill="none" stroke={INK} strokeWidth="3.6" strokeLinecap="round" strokeLinejoin="round" />
        <path d="M -0.8 -5 L 4.2 -4.6 L 5.0 0" fill="none" stroke={styleInfo.bottomColor} strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round" />
        <ellipse cx={5.8} cy={0.5} rx={2.0} ry={1.0} fill={styleInfo.shoeColor} />

        {/* Torso */}
        <path
          d="M -3.5 -14.8 Q -3.9 -6 -2.1 -4.2 L 2.2 -4.2 Q 3.1 -9.5 2.4 -14.8 Z"
          fill={styleInfo.topColor}
          stroke={INK}
          strokeWidth="0.95"
        />
        {styleInfo.isSaree && (
          <path d="M -2.9 -14.0 L 2.0 -5.0" stroke={styleInfo.accentColor} strokeWidth="1.5" strokeLinecap="round" />
        )}

        {renderArm("M 0.2 -13.2 L 3.4 -8.6 L 1.6 -6.2", 1.6, -6.2, 2.2)}

        <circle cx={6.4} cy={0.8} r={1.65} fill="#115E59" stroke={INK} strokeWidth="0.75" />
        <circle cx={-3.2} cy={-3} r={3.6} fill="none" stroke="#5EEAD4" strokeWidth="0.75" />

        {renderHead(-19.5, "side")}
      </g>
    );
  }

  // SEATED BANQUET GUEST POSES
  if (pose === "sit-side" || pose === "sit-front" || pose === "sit-back") {
    const isBack = pose === "sit-back";
    const isFront = pose === "sit-front";
    return (
      <g transform={`scale(${s * flip}, ${s})`}>
        {highlight && <circle cx={0} cy={-13} r={13} fill="#F59E0B" opacity="0.36" />}
        <ellipse cx={0} cy={2.2} rx={6.0} ry={2.7} fill="#3E2D20" opacity="0.18" />

        {/* Slim Wooden Chair Frame (clean & subtle) */}
        <line x1={-3.0} y1={-3.2} x2={-3.2} y2={2.0} stroke="#5C4028" strokeWidth="1.15" />
        <line x1={3.0} y1={-3.2} x2={3.2} y2={2.0} stroke="#5C4028" strokeWidth="1.15" />
        {!isFront && !isBack && (
          <path
            d="M -3.8 -12.6 L -3.8 -3.2"
            stroke="#5C4028"
            strokeWidth="1.4"
            strokeLinecap="round"
          />
        )}
        <ellipse cx={0} cy={-3.1} rx={4.4} ry={2.1} fill="#B88E60" stroke={INK} strokeWidth="0.85" />

        {/* Outlined Seated Legs */}
        {pose === "sit-side" ? (
          <g>
            <path d="M -0.8 -4.0 L 4.0 -4.0 L 4.5 1.8" fill="none" stroke={INK} strokeWidth="3.6" strokeLinecap="round" strokeLinejoin="round" />
            <path d="M -0.8 -4.0 L 4.0 -4.0 L 4.5 1.8" fill="none" stroke={styleInfo.bottomColor} strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round" />
            <ellipse cx={5.3} cy={2.0} rx={2.0} ry={1.0} fill={styleInfo.shoeColor} />
          </g>
        ) : (
          <g>
            <rect x={-2.9} y={-3.2} width={2.3} height={5.0} rx={1} fill={styleInfo.bottomColor} stroke={INK} strokeWidth="0.8" />
            <rect x={0.6} y={-3.2} width={2.3} height={5.0} rx={1} fill={styleInfo.bottomColor} stroke={INK} strokeWidth="0.8" />
            <ellipse cx={-1.75} cy={2.2} rx={1.6} ry={0.9} fill={styleInfo.shoeColor} />
            <ellipse cx={1.75} cy={2.2} rx={1.6} ry={0.9} fill={styleInfo.shoeColor} />
          </g>
        )}

        {/* Tailored Torso with Indian Zari Collar & Sash Trim */}
        <path
          d={
            isFront || isBack
              ? "M -4.2 -14.6 Q -4.5 -6.5 -3.3 -3.6 L 3.3 -3.6 Q 4.5 -6.5 4.2 -14.6 Q 0 -15.8 -4.2 -14.6 Z"
              : "M -3.4 -14.6 Q -3.8 -6.5 -2.3 -3.6 L 2.7 -3.6 Q 3.7 -8.5 3.0 -14.6 Z"
          }
          fill={styleInfo.topColor}
          stroke={INK}
          strokeWidth="1.1"
        />
        {styleInfo.isSaree ? (
          <>
            <path d="M -3.0 -13.8 L 2.6 -4.2" stroke={styleInfo.accentColor} strokeWidth="1.9" strokeLinecap="round" />
            <path d="M -2.5 -14.2 L 2.9 -4.8" stroke="#FDE68A" strokeWidth="0.65" strokeLinecap="round" opacity="0.85" />
          </>
        ) : (
          !isBack && (
            <>
              <path d={isFront ? "M -1.5 -14.6 L 0 -12.6 L 1.5 -14.6" : "M -0.4 -14.6 L 1.4 -12.5"} fill="none" stroke={styleInfo.accentColor} strokeWidth="1.1" strokeLinecap="round" />
              <line x1={isFront ? 0 : 1.0} y1={-12.6} x2={isFront ? 0 : 1.0} y2={-5.0} stroke={styleInfo.accentColor} strokeWidth="0.95" strokeDasharray="1.1 1.3" />
              {!isFront && <rect x={-1.8} y={-11.5} width={1.5} height={1.1} rx={0.25} fill="#FDE68A" />}
            </>
          )
        )}

        {/* Slim Chair Backrest Bar for Back View */}
        {isBack && (
          <path
            d="M -3.4 -9.5 Q 0 -10.5 3.4 -9.5 L 3.4 -5.8 Q 0 -6.4 -3.4 -5.8 Z"
            fill="#C9A276"
            stroke={INK}
            strokeWidth="0.85"
          />
        )}

        {/* Inked Sleeves & Hands */}
        {!isBack && (
          isFront ? (
            <>
              {renderArm("M -3.5 -13.2 L -4.8 -8.5 L -2.0 -7.2", -2.0, -7.2, 2.0)}
              {renderArm("M 3.5 -13.2 L 4.8 -8.5 L 2.0 -7.2", 2.0, -7.2, 2.0)}
            </>
          ) : (
            renderArm("M 1.2 -13.0 L 4.2 -8.2 L 2.6 -6.4", 2.6, -6.4, 2.1)
          )
        )}

        {renderHead(-19.0, isBack ? "back" : isFront ? "front" : "side")}
      </g>
    );
  }

  // WALKING & STANDING EDITORIAL HUMAN SILHOUETTES
  return (
    <g transform={`scale(${s * flip}, ${s})`}>
      {highlight && <circle cx={0} cy={-16} r={14} fill="#F59E0B" opacity="0.36" />}

      {/* Soft ground shadow */}
      <ellipse
        cx={0}
        cy={1.6}
        rx={isWalking ? 5.4 - Math.abs(stride) * 0.5 : 5.2}
        ry={2.0}
        fill="#1E293B"
        opacity="0.22"
      />

      <g transform={`translate(0, ${strideBounce}) rotate(${isWalking ? 3.0 : 0}, 0, -10)`}>
        {/* Back Arm */}
        {renderArm(
          `M -1.8 -19.8 Q ${-3.2 - armSwing * 0.45} -14.6 ${-2.4 - armSwing} -10.4`,
          -2.4 - armSwing,
          -10.2,
          2.0
        )}

        {/* Legs / Saree Skirt (Sleeker longer stride ~12.5 units) */}
        {styleInfo.isSaree ? (
          <g>
            <ellipse cx={-1.5 + backLegDx * 0.5} cy={1.0 - backLift * 0.45} rx={1.9} ry={0.95} fill={styleInfo.shoeColor} />
            <ellipse cx={1.6 + frontLegDx * 0.5} cy={1.2 - frontLift * 0.45} rx={2.0} ry={1.0} fill={styleInfo.shoeColor} />
            <path
              d={`M -2.9 -12.2 L ${-4.2 + backLegDx * 0.32} 0.3 Q 0 1.2 ${4.2 + frontLegDx * 0.32} 0.3 L 2.9 -12.2 Z`}
              fill={styleInfo.bottomColor}
              stroke={INK}
              strokeWidth="0.95"
            />
            <path
              d={`M -1.8 -11.2 L ${-0.9 + stride * 0.7} 0.1`}
              stroke={styleInfo.accentColor}
              strokeWidth="1.05"
              opacity="0.85"
            />
          </g>
        ) : (
          <g>
            {/* Back Leg */}
            <path
              d={`M -1.2 -12.2 L ${-0.8 + backLegDx * 0.65} ${-5.8 - backLift * 0.4} L ${-1.2 + backLegDx} ${0.5 - backLift}`}
              fill="none"
              stroke={INK}
              strokeWidth="3.35"
              strokeLinecap="round"
              strokeLinejoin="round"
            />
            <path
              d={`M -1.2 -12.2 L ${-0.8 + backLegDx * 0.65} ${-5.8 - backLift * 0.4} L ${-1.2 + backLegDx} ${0.5 - backLift}`}
              fill="none"
              stroke={styleInfo.bottomColor}
              strokeWidth="2.0"
              strokeLinecap="round"
              strokeLinejoin="round"
            />
            <ellipse cx={-0.4 + backLegDx} cy={1.0 - backLift} rx={2.05} ry={0.95} fill={styleInfo.shoeColor} />

            {/* Front Leg */}
            <path
              d={`M 1.2 -12.2 L ${1.9 + frontLegDx * 0.7} ${-5.8 - frontLift * 0.5} L ${1.3 + frontLegDx} ${0.6 - frontLift}`}
              fill="none"
              stroke={INK}
              strokeWidth="3.45"
              strokeLinecap="round"
              strokeLinejoin="round"
            />
            <path
              d={`M 1.2 -12.2 L ${1.9 + frontLegDx * 0.7} ${-5.8 - frontLift * 0.5} L ${1.3 + frontLegDx} ${0.6 - frontLift}`}
              fill="none"
              stroke={styleInfo.bottomColor}
              strokeWidth="2.1"
              strokeLinecap="round"
              strokeLinejoin="round"
            />
            <ellipse cx={2.1 + frontLegDx} cy={1.15 - frontLift} rx={2.15} ry={1.0} fill={styleInfo.shoeColor} />
          </g>
        )}

        {/* Fitted Sherwani / Kurta / Blouse Torso */}
        <path
          d={
            styleInfo.isSaree
              ? "M -3.4 -21.0 Q 0 -22.0 3.4 -21.0 L 3.0 -12.0 L -3.0 -12.0 Z"
              : "M -3.7 -21.0 Q 0 -22.0 3.7 -21.0 L 3.3 -9.8 Q 0 -9.0 -3.3 -9.8 Z"
          }
          fill={styleInfo.topColor}
          stroke={INK}
          strokeWidth="1.1"
        />

        {styleInfo.isSaree ? (
          <>
            <path d="M -3.0 -20.2 L 3.0 -12.2" stroke={styleInfo.accentColor} strokeWidth="2.0" strokeLinecap="round" />
            <path d="M -2.5 -20.5 L 3.2 -12.8" stroke="#FDE68A" strokeWidth="0.65" strokeLinecap="round" />
          </>
        ) : styleInfo.isServer ? (
          <path
            d="M -2.3 -20.5 L 2.3 -20.5 L 2.1 -11.5 L -2.1 -11.5 Z"
            fill="#881337"
            stroke={INK}
            strokeWidth="0.8"
          />
        ) : (
          <>
            <path d="M -0.8 -20.8 L 1.2 -18.8" fill="none" stroke={styleInfo.accentColor} strokeWidth="1.1" strokeLinecap="round" />
            <line
              x1={1.0}
              y1={-19.5}
              x2={1.0}
              y2={-11.2}
              stroke={styleInfo.accentColor}
              strokeWidth="1.05"
              strokeDasharray="1.2 1.4"
            />
            <rect x={-1.9} y={-17.8} width={1.5} height={1.1} rx={0.25} fill="#FDE68A" />
          </>
        )}

        {/* Front Arm + Props */}
        {styleInfo.prop === "tray" ? (
          <g>
            {renderArm("M 2.3 -19.6 L 4.8 -14.8 L 7.4 -15.4", 7.4, -15.4, 1.9)}
            <g transform="translate(8.9, -16.8)">
              <ellipse cx={0} cy={0} rx={4.8} ry={1.8} fill="#E5B95C" stroke={INK} strokeWidth="0.85" />
              <rect x={-2.7} y={-2.5} width={2.0} height={2.2} rx={0.4} fill="#FFFDF8" stroke={INK} strokeWidth="0.55" />
              <rect x={0.6} y={-2.7} width={2.0} height={2.4} rx={0.4} fill="#FFFDF8" stroke={INK} strokeWidth="0.55" />
            </g>
          </g>
        ) : styleInfo.prop === "teacup" ? (
          <g>
            {renderArm("M 2.2 -19.6 L 4.7 -15.2 L 3.5 -20.8", 3.5, -20.8, 1.9)}
            <rect x={3.3} y={-22.2} width={2.2} height={1.8} rx={0.45} fill="#FFFFFF" stroke={INK} strokeWidth="0.6" />
          </g>
        ) : (
          <g>
            {styleInfo.prop === "purse" && (
              <rect x={-5.2} y={-13.6} width={3.2} height={2.8} rx={0.7} fill="#D97706" stroke={INK} strokeWidth="0.7" />
            )}
            {renderArm(
              `M 2.3 -19.6 Q ${3.7 + armSwing * 0.65} -14.2 ${2.6 + armSwing} -10.2`,
              2.6 + armSwing,
              -10.0,
              2.0
            )}
          </g>
        )}

        {/* Clean Proportioned Head */}
        {renderHead(-24.8, "side")}
      </g>
    </g>
  );
};

interface SpeechBubbleProps {
  x: number;
  y: number;
  text: string;
  tone?: "laugh" | "chat" | "warm";
  durationSec?: number;
  delaySec?: number;
}

export const SpeechBubble: React.FC<SpeechBubbleProps> = ({
  x,
  y,
  text,
  tone = "chat",
  durationSec = 9,
  delaySec = 0,
}) => {
  const w = Math.max(38, text.length * 5.6 + 14);
  const bg =
    tone === "laugh" ? "#FEF3C7" : tone === "warm" ? "#FFE4E6" : "#FFFDF8";
  const border =
    tone === "laugh" ? "#B45309" : tone === "warm" ? "#9B2C3E" : INK;

  return (
    <g transform={`translate(${x}, ${y})`} className="pointer-events-none select-none">
      <g
        className="anim-bubble"
        style={
          {
            "--bub-dur": `${durationSec}s`,
            "--bub-delay": `${delaySec}s`,
          } as React.CSSProperties
        }
      >
        <rect
          x={-w / 2}
          y={-21}
          width={w}
          height={16}
          rx={7}
          fill={bg}
          stroke={border}
          strokeWidth="1.2"
        />
        <path
          d="M -3.5 -5 L 0 0 L 3.5 -5"
          fill={bg}
          stroke={border}
          strokeWidth="1.2"
          strokeLinejoin="round"
        />
        <line x1={-3} y1={-5} x2={3} y2={-5} stroke={bg} strokeWidth="1.6" />
        <text
          x={0}
          y={-10}
          textAnchor="middle"
          fontSize="7.8"
          fontWeight="700"
          fill={border}
        >
          {text}
        </text>
      </g>
    </g>
  );
};
