import React from "react";
import type { Opening, VenueConfig } from "../../types/wedding";
import { getCanvasDimensions, type IsoConfig, projectPoint, projectPoly } from "./isoProjection";
import { CharacterSprite, deriveCharacterStyle, SpeechBubble } from "./StorybookCharacters";

interface ExteriorSceneProps {
  venue: VenueConfig;
  iso: IsoConfig;
  reducedMotion: boolean;
}

const ExteriorSceneInner: React.FC<ExteriorSceneProps> = ({
  venue,
  iso,
  reducedMotion,
}) => {
  const W = venue.width;
  const H = venue.height;
  const isIso = iso.mode === "isometric";

  const southEnt: Opening | undefined =
    venue.openings.find((o) => o.kind === "entrance" && o.wall === "south") ??
    venue.openings.find((o) => o.kind === "entrance");

  const entCenter =
    southEnt && southEnt.wall === "south"
      ? southEnt.offset + southEnt.length / 2
      : W / 2;
  const entHalf =
    southEnt && southEnt.wall === "south"
      ? Math.max(2.2, southEnt.length / 2)
      : 3.0;

  const exteriorTrees: Array<{ gx: number; gy: number; s: number; kind: "pine" | "bush" }> = [
    { gx: -5.5, gy: H * 0.08, s: 1.45, kind: "pine" },
    { gx: -3.2, gy: H * 0.28, s: 1.35, kind: "pine" },
    { gx: -6.8, gy: H * 0.50, s: 1.5, kind: "pine" },
    { gx: -4.2, gy: H * 0.74, s: 1.4, kind: "pine" },
    { gx: -2.4, gy: H * 0.94, s: 1.25, kind: "pine" },
    { gx: W * 0.06, gy: -3.6, s: 1.4, kind: "pine" },
    { gx: W * 0.24, gy: -4.5, s: 1.45, kind: "pine" },
    { gx: W * 0.48, gy: -4.2, s: 1.35, kind: "pine" },
    { gx: W * 0.72, gy: -4.5, s: 1.45, kind: "pine" },
    { gx: W * 0.92, gy: -3.4, s: 1.4, kind: "pine" },
    { gx: W + 3.4, gy: H * 0.10, s: 1.4, kind: "pine" },
    { gx: W + 6.0, gy: H * 0.34, s: 1.5, kind: "pine" },
    { gx: W + 3.0, gy: H * 0.62, s: 1.3, kind: "pine" },
    { gx: W + 5.8, gy: H * 0.86, s: 1.45, kind: "pine" },
    { gx: W * 0.12, gy: H + 2.1, s: 1.15, kind: "bush" },
    { gx: W * 0.28, gy: H + 2.0, s: 1.05, kind: "bush" },
    { gx: W * 0.72, gy: H + 2.0, s: 1.05, kind: "bush" },
    { gx: W * 0.88, gy: H + 2.1, s: 1.15, kind: "bush" },
    { gx: W * 0.14, gy: H + 5.8, s: 1.4, kind: "pine" },
    { gx: W * 0.86, gy: H + 5.6, s: 1.4, kind: "pine" },
  ];

  const chaiX = -4.2;
  const chaiY = H * 0.64;
  const bonfireX = W + 4.4;
  const bonfireY = H * 0.24;
  const carX = entCenter + 8.5;
  const carY = H + 4.2;

  const fairySpans: Array<[number, number, number, number, number]> = [
    [-4.2, H * 0.10, 0, 0, 3.4],
    [-4.0, H * 0.30, -4.0, H * 0.78, 3.0],
    [W * 0.08, -3.5, W * 0.34, -3.5, 3.2],
    [W * 0.66, -3.5, W * 0.92, -3.5, 3.2],
    [W + 0.2, H * 0.10, W + 4.6, H * 0.32, 3.1],
    [W + 0.2, H * 0.62, W + 4.6, H * 0.86, 3.0],
    [entCenter - 4.4, H + 1.5, entCenter - 5.8, H + 5.2, 2.7],
    [entCenter + 4.4, H + 1.5, entCenter + 5.8, H + 5.2, 2.7],
  ];

  return (
    <g className="pointer-events-none select-none">
      <defs>
        <radialGradient id="winter-night-ground" cx="50%" cy="48%" r="72%">
          <stop offset="0%" stopColor="#172A46" />
          <stop offset="55%" stopColor="#101F36" />
          <stop offset="100%" stopColor="#091322" />
        </radialGradient>
        <radialGradient id="winter-lantern-warm" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stopColor="#FCD34D" stopOpacity="0.82" />
          <stop offset="50%" stopColor="#F59E0B" stopOpacity="0.3" />
          <stop offset="100%" stopColor="#F59E0B" stopOpacity="0" />
        </radialGradient>
        <radialGradient id="doorway-warm-spill" cx="50%" cy="15%" r="80%">
          <stop offset="0%" stopColor="#FBBF24" stopOpacity="0.52" />
          <stop offset="55%" stopColor="#F59E0B" stopOpacity="0.16" />
          <stop offset="100%" stopColor="#F59E0B" stopOpacity="0" />
        </radialGradient>
        <radialGradient id="aurora-estate-glow" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stopColor="#38BDF8" stopOpacity="0.22" />
          <stop offset="48%" stopColor="#6EE7B7" stopOpacity="0.09" />
          <stop offset="100%" stopColor="#0EA5E9" stopOpacity="0" />
        </radialGradient>
        <linearGradient id="snowdrift-grad" x1="0%" y1="0%" x2="0%" y2="100%">
          <stop offset="0%" stopColor="#F0F7FF" stopOpacity="0.92" />
          <stop offset="65%" stopColor="#CBE0F5" stopOpacity="0.82" />
          <stop offset="100%" stopColor="#89A9CC" stopOpacity="0.48" />
        </linearGradient>
      </defs>

      {/* Infinite Dark Winter Evening Sky & Snowy Grounds (Zero empty screen margin!) */}
      <rect x={-5000} y={-5000} width={15000} height={15000} fill="url(#winter-night-ground)" />

      {/* Broad moonlight snow-covered winter estate lawns extending well beyond any camera pan */}
      <polygon
        points={projectPoly(iso, [
          [-55, -50, 0],
          [W + 55, -50, 0],
          [W + 55, H + 55, 0],
          [-55, H + 55, 0],
        ])}
        fill="#152740"
        opacity="0.8"
      />

      {/* Soft Aurora Borealis Frost Wash over Far North & West Grounds */}
      {(() => {
        const northGlow = projectPoint(iso, W * 0.45, -14, 0);
        const westGlow = projectPoint(iso, -16, H * 0.3, 0);
        return (
          <g className="pointer-events-none">
            <ellipse cx={northGlow.x} cy={northGlow.y} rx={980} ry={340} fill="url(#aurora-estate-glow)" className="anim-aurora" />
            <ellipse cx={westGlow.x} cy={westGlow.y} rx={680} ry={290} fill="url(#aurora-estate-glow)" opacity="0.65" />
          </g>
        );
      })()}

      {/* Twinkling Winter Starfield across the outer moonlit sky */}
      {Array.from({ length: 48 }, (_, i) => {
        const angle = (i * 2.399963) % (Math.PI * 2);
        const ring = 1.18 + (i % 5) * 0.16;
        const gx = W / 2 + Math.cos(angle) * (W * 0.56 * ring + 6);
        const gy = H / 2 + Math.sin(angle) * (H * 0.56 * ring + 6);
        const p = projectPoint(iso, gx, gy, 0);
        return (
          <circle
            key={`star-${i}`}
            cx={p.x}
            cy={p.y}
            r={1.6 + (i % 3) * 0.85}
            fill={i % 4 === 0 ? "#BAE6FD" : "#F8FAFC"}
            className="anim-twinkle"
            style={
              {
                "--twinkle-dur": `${(3.1 + (i % 5) * 0.8).toFixed(2)}s`,
                "--twinkle-delay": `${-((i * 0.9) % 5).toFixed(2)}s`,
              } as React.CSSProperties
            }
          />
        );
      })}

      {/* Snow-blanketed stone promenade & outer snowbanks */}
      <polygon
        points={projectPoly(iso, [
          [-5.8, -4.2, 0],
          [W + 5.8, -4.2, 0],
          [W + 5.8, H + 4.5, 0],
          [-5.8, H + 4.5, 0],
        ])}
        fill="#243B5A"
        stroke="#6286B2"
        strokeWidth="1.4"
        opacity="0.9"
      />
      {/* Sculpted outer snowdrift mounds cradling the winter estate */}
      {[
        { gx: -5.4, gy: H * 0.18, rx: 112, ry: 44 },
        { gx: -5.6, gy: H * 0.82, rx: 118, ry: 46 },
        { gx: W * 0.16, gy: -4.2, rx: 138, ry: 42 },
        { gx: W * 0.82, gy: -4.1, rx: 134, ry: 42 },
        { gx: W + 0.8, gy: H + 4.2, rx: 120, ry: 40 },
        { gx: entCenter - 8.2, gy: H + 4.6, rx: 124, ry: 44 },
        { gx: entCenter + 11.4, gy: H + 6.4, rx: 110, ry: 38 },
        { gx: W * 0.5, gy: -4.8, rx: 165, ry: 48 },
        { gx: -7.5, gy: H * 0.45, rx: 125, ry: 48 },
        { gx: W + 7.2, gy: H * 0.48, rx: 130, ry: 48 },
      ].map((m, idx) => {
        const mp = projectPoint(iso, m.gx, m.gy, 0);
        return (
          <ellipse
            key={`drift-${idx}`}
            cx={mp.x}
            cy={mp.y}
            rx={m.rx}
            ry={m.ry}
            fill="url(#snowdrift-grad)"
            opacity={0.42 + (idx % 3) * 0.08}
          />
        );
      })}
      <polygon
        points={projectPoly(iso, [
          [-2.0, -1.8, 0],
          [W + 2.0, -1.8, 0],
          [W + 2.0, H + 1.8, 0],
          [-2.0, H + 1.8, 0],
        ])}
        fill="#D6E6F7"
        stroke="#F0F8FF"
        strokeWidth="1.4"
        opacity="0.58"
      />

      {/* Frozen Dark-Blue Winter Brook & Wooden Footbridge */}
      <g>
        {/* Soft snowbank edges along frozen stream */}
        <polygon
          points={projectPoly(iso, [
            [W + 1.25, -6.0, 0],
            [W + 5.85, -6.0, 0],
            [W + 7.1, H + 5.0, 0],
            [W + 2.0, H + 5.0, 0],
          ])}
          fill="#DCEAF8"
          opacity="0.4"
        />
        <polygon
          points={projectPoly(iso, [
            [W + 1.8, -6.0, 0],
            [W + 5.2, -6.0, 0],
            [W + 6.4, H + 5.0, 0],
            [W + 2.6, H + 5.0, 0],
          ])}
          fill="#1D4D75"
          stroke="#7DD3FC"
          strokeWidth="1.5"
        />
        {/* Crisp crystalline ice shimmer lines */}
        {[H * 0.08, H * 0.22, H * 0.36, H * 0.50, H * 0.64, H * 0.84].map((by, idx) => {
          const p0 = projectPoint(iso, W + 2.55, by, 0);
          const p1 = projectPoint(iso, W + 4.45, by + 1.45, 0);
          return (
            <g key={idx}>
              <line
                x1={p0.x}
                y1={p0.y}
                x2={p1.x}
                y2={p1.y}
                stroke="#E0F2FE"
                strokeWidth="2.1"
                strokeLinecap="round"
                opacity="0.72"
              />
              <line
                x1={p0.x + 8}
                y1={p0.y + 4}
                x2={p1.x - 10}
                y2={p1.y + 10}
                stroke="#BAE6FD"
                strokeWidth="0.9"
                strokeLinecap="round"
                opacity="0.45"
              />
            </g>
          );
        })}
        <polygon
          points={projectPoly(iso, [
            [W + 1.5, H * 0.68, 0.25],
            [W + 6.0, H * 0.68, 0.25],
            [W + 6.0, H * 0.78, 0.25],
            [W + 1.5, H * 0.78, 0.25],
          ])}
          fill="#8C5A34"
          stroke="#1B1E23"
          strokeWidth="1.2"
        />
        {/* Snow-dusted wooden bridge railings */}
        {[H * 0.68, H * 0.78].map((ry, ri) => {
          const a = projectPoint(iso, W + 1.6, ry, 0.75);
          const b = projectPoint(iso, W + 5.9, ry, 0.75);
          return (
            <g key={`rail-${ri}`}>
              <line x1={a.x} y1={a.y} x2={b.x} y2={b.y} stroke="#5C3A21" strokeWidth="3.2" strokeLinecap="round" />
              <line x1={a.x} y1={a.y - 1.5} x2={b.x} y2={b.y - 1.5} stroke="#F0F8FF" strokeWidth="1.8" strokeLinecap="round" opacity="0.92" />
            </g>
          );
        })}
        {(() => {
          const b1 = projectPoint(iso, W + 3.2, H * 0.73, 0.3);
          const b2 = projectPoint(iso, W + 4.3, H * 0.74, 0.3);
          return (
            <g>
              <g transform={`translate(${b1.x}, ${b1.y})`}>
                <CharacterSprite styleInfo={deriveCharacterStyle("bridge-1")} scale={1.15} facing="right" pose="stand" laughing />
              </g>
              <g transform={`translate(${b2.x}, ${b2.y})`}>
                <CharacterSprite styleInfo={deriveCharacterStyle("bridge-2")} scale={1.15} facing="left" pose="stand" />
              </g>
            </g>
          );
        })()}
      </g>

      {/* Cozy Outdoor Bonfire glowing on Dark Snow */}
      <g>
        {(() => {
          const fp = projectPoint(iso, bonfireX - 0.8, bonfireY + 4.2, 0);
          const f1 = projectPoint(iso, bonfireX - 2.1, bonfireY + 3.8, 0);
          const f2 = projectPoint(iso, bonfireX - 2.2, bonfireY + 5.1, 0);
          const f3 = projectPoint(iso, bonfireX + 0.6, bonfireY + 4.6, 0);
          return (
            <g>
              <ellipse cx={fp.x} cy={fp.y} rx={68} ry={40} fill="url(#winter-lantern-warm)" />
              <ellipse cx={fp.x} cy={fp.y} rx={16} ry={9.5} fill="#57534E" stroke="#1B1E23" strokeWidth="1.3" />
              <path
                d={`M ${fp.x - 7} ${fp.y} Q ${fp.x} ${fp.y - 22} ${fp.x + 7} ${fp.y} Z`}
                fill="#F97316"
                stroke="#B45309"
                strokeWidth="1"
                className="anim-diya"
              />
              <path d={`M ${fp.x - 3.5} ${fp.y} Q ${fp.x} ${fp.y - 14} ${fp.x + 3.5} ${fp.y} Z`} fill="#FEF08A" />
              <g transform={`translate(${f1.x}, ${f1.y})`}>
                <CharacterSprite styleInfo={deriveCharacterStyle("bonfire-1")} scale={1.15} facing="right" pose="stand" laughing />
              </g>
              <g transform={`translate(${f2.x}, ${f2.y})`}>
                <CharacterSprite styleInfo={deriveCharacterStyle("bonfire-2")} scale={1.15} facing="right" pose="stand" />
              </g>
              <g transform={`translate(${f3.x}, ${f3.y})`}>
                <CharacterSprite styleInfo={deriveCharacterStyle("bonfire-3")} scale={1.15} facing="left" pose="stand" laughing />
              </g>
              {!reducedMotion && (
                <SpeechBubble x={f1.x} y={f1.y - 34} text="So warm!" tone="warm" durationSec={9.5} delaySec={-3} />
              )}
            </g>
          );
        })()}
      </g>

      {/* Warm Light Spill through North & West Windows onto Dark Exterior Snow */}
      {venue.openings.map((op) => {
        if (op.kind !== "window") return null;
        if (op.wall === "north") {
          const wp = projectPoint(iso, op.offset + op.length / 2, -1.2, 0);
          return <ellipse key={op.opening_id} cx={wp.x} cy={wp.y} rx={52} ry={28} fill="#FBBF24" opacity="0.2" />;
        }
        if (op.wall === "west") {
          const wp = projectPoint(iso, -1.2, op.offset + op.length / 2, 0);
          return <ellipse key={op.opening_id} cx={wp.x} cy={wp.y} rx={52} ry={28} fill="#FBBF24" opacity="0.2" />;
        }
        return null;
      })}

      {/* Grand Entrance Stone Driveway & Warm Light Spill */}
      <polygon
        points={projectPoly(iso, [
          [entCenter - entHalf * 0.72, H + 0.2, 0],
          [entCenter + entHalf * 0.72, H + 0.2, 0],
          [entCenter + entHalf * 1.25, H + 9.0, 0],
          [entCenter - entHalf * 1.25, H + 9.0, 0],
        ])}
        fill="#394B63"
        stroke="#6B83A3"
        strokeWidth="1.4"
      />
      {(() => {
        const dp = projectPoint(iso, entCenter, H + 2.2, 0);
        return <ellipse cx={dp.x} cy={dp.y} rx={115} ry={65} fill="url(#doorway-warm-spill)" />;
      })()}
      {[0.35, 0.7, 1.05].map((dy, idx) => (
        <polygon
          key={idx}
          points={projectPoly(iso, [
            [entCenter - entHalf * 0.74, H + dy - 0.3, 0],
            [entCenter + entHalf * 0.74, H + dy - 0.3, 0],
            [entCenter + entHalf * 0.74, H + dy, 0],
            [entCenter - entHalf * 0.74, H + dy, 0],
          ])}
          fill={idx === 0 ? "#8B755E" : "#B59E82"}
          stroke="#1B1E23"
          strokeWidth="0.95"
        />
      ))}

      {/* Warm Illuminated Outdoor Masala Chai Bazaar */}
      <g>
        {(() => {
          const stallGlow = projectPoint(iso, chaiX + 0.5, chaiY + 0.5, 0);
          const kettlePt = projectPoint(iso, chaiX + 0.3, chaiY, isIso ? 0.9 : 0);
          const signPt = projectPoint(iso, chaiX, chaiY + 1.65, isIso ? 1.9 : 0);
          const vendorPt = projectPoint(iso, chaiX - 0.3, chaiY - 0.2, 0);
          const g1Pt = projectPoint(iso, chaiX + 2.2, chaiY + 0.4, 0);
          const g2Pt = projectPoint(iso, chaiX + 3.0, chaiY + 1.3, 0);

          return (
            <g>
              <ellipse cx={stallGlow.x} cy={stallGlow.y} rx={78} ry={46} fill="url(#winter-lantern-warm)" />
              {isIso && (
                <>
                  <polygon
                    points={projectPoly(iso, [
                      [chaiX - 1.8, chaiY - 1.5, 0],
                      [chaiX + 1.8, chaiY - 1.5, 0],
                      [chaiX + 1.8, chaiY + 1.5, 0],
                      [chaiX - 1.8, chaiY + 1.5, 0],
                    ])}
                    fill="#854D0E"
                    stroke="#1B1E23"
                    strokeWidth="1"
                  />
                  {[
                    [chaiX - 1.5, chaiY - 1.2],
                    [chaiX + 1.5, chaiY - 1.2],
                    [chaiX + 1.5, chaiY + 1.2],
                    [chaiX - 1.5, chaiY + 1.2],
                  ].map(([px, py], i) => {
                    const a = projectPoint(iso, px, py, 0);
                    const b = projectPoint(iso, px, py, 2.0);
                    return <line key={i} x1={a.x} y1={a.y} x2={b.x} y2={b.y} stroke="#1B1E23" strokeWidth="2.0" />;
                  })}
                  <polygon
                    points={projectPoly(iso, [
                      [chaiX - 1.9, chaiY - 1.6, 2.0],
                      [chaiX + 1.9, chaiY - 1.6, 2.0],
                      [chaiX + 1.9, chaiY + 1.6, 2.0],
                      [chaiX - 1.9, chaiY + 1.6, 2.0],
                    ])}
                    fill="#D97706"
                    stroke="#1B1E23"
                    strokeWidth="1.3"
                  />
                  <polygon
                    points={projectPoly(iso, [
                      [chaiX - 1.9, chaiY + 1.6, 2.0],
                      [chaiX + 1.9, chaiY + 1.6, 2.0],
                      [chaiX + 1.9, chaiY + 1.6, 1.65],
                      [chaiX - 1.9, chaiY + 1.6, 1.65],
                    ])}
                    fill="#BE185D"
                    stroke="#1B1E23"
                    strokeWidth="1"
                  />
                  {/* Thick fresh winter snow blanket & tiny icicles on Chai Bazaar roof */}
                  <polygon
                    points={projectPoly(iso, [
                      [chaiX - 1.75, chaiY - 1.45, 2.06],
                      [chaiX + 1.75, chaiY - 1.45, 2.06],
                      [chaiX + 1.65, chaiY + 1.35, 2.06],
                      [chaiX - 1.65, chaiY + 1.35, 2.06],
                    ])}
                    fill="#F4F9FF"
                    stroke="#CBDDF0"
                    strokeWidth="0.9"
                    opacity="0.95"
                  />
                  {[-1.4, -0.7, 0, 0.7, 1.4].map((dx, ii) => {
                    const ic = projectPoint(iso, chaiX + dx, chaiY + 1.62, 1.65);
                    const len = 5 + (ii % 2) * 3.5;
                    return (
                      <polygon
                        key={`chai-ic-${ii}`}
                        points={`${ic.x - 1.8},${ic.y} ${ic.x + 1.8},${ic.y} ${ic.x},${ic.y + len}`}
                        fill="#E0F2FE"
                        opacity="0.88"
                      />
                    );
                  })}
                </>
              )}
              <g transform={`translate(${vendorPt.x}, ${vendorPt.y})`}>
                <CharacterSprite styleInfo={deriveCharacterStyle("chai-vendor", { isServer: true })} scale={1.15} facing="right" pose="stand" laughing />
              </g>
              <g transform={`translate(${g1Pt.x}, ${g1Pt.y})`}>
                <CharacterSprite styleInfo={deriveCharacterStyle("chai-g1", { prop: "teacup" })} scale={1.15} facing="left" pose="stand" laughing />
              </g>
              <g transform={`translate(${g2Pt.x}, ${g2Pt.y})`}>
                <CharacterSprite styleInfo={deriveCharacterStyle("chai-g2", { prop: "teacup" })} scale={1.15} facing="left" pose="stand" />
              </g>
              {!reducedMotion && (
                <SpeechBubble x={g1Pt.x} y={g1Pt.y - 34} text="Garama-garam chai!" tone="laugh" durationSec={10} delaySec={-1.5} />
              )}
              {!reducedMotion &&
                [0, 1.4].map((d, i) => (
                  <path
                    key={i}
                    d={`M ${kettlePt.x + i * 5} ${kettlePt.y} Q ${kettlePt.x - 4} ${kettlePt.y - 8} ${kettlePt.x + 4} ${kettlePt.y - 18}`}
                    fill="none"
                    stroke="#FFFFFF"
                    strokeWidth="2"
                    strokeLinecap="round"
                    className="anim-steam"
                    style={{ "--steam-delay": `-${d}s` } as React.CSSProperties}
                  />
                ))}
              <rect x={signPt.x - 28} y={signPt.y - 7} width={56} height={13} rx={4} fill="#FFFDF7" stroke="#1B1E23" strokeWidth="1" />
              <text x={signPt.x} y={signPt.y + 2} textAnchor="middle" fontSize="7.2" fontWeight="700" fill="#7F1D3A">
                CHAI BAZAAR
              </text>
            </g>
          );
        })()}
      </g>

      {/* Baraat Welcome Band & Vintage Wedding Car */}
      {(() => {
        const cp = projectPoint(iso, carX, carY, 0);
        const dhol1 = projectPoint(iso, entCenter - 4.2, H + 3.2, 0);
        const dhol2 = projectPoint(iso, entCenter - 3.0, H + 4.2, 0);
        return (
          <g>
            <g transform={`translate(${cp.x}, ${cp.y}) scale(1.25)`}>
              <ellipse cx={2} cy={7} rx={26} ry={11} fill="#050B14" opacity="0.45" />
              <path
                d="M -22 3 L -19 -6 L -8 -12 L 10 -12 L 19 -5 L 22 3 Z"
                fill="#FBF6EC"
                stroke="#1B1E23"
                strokeWidth="1.3"
              />
              {/* Soft snow dusting on vintage car roof */}
              <path d="M -8 -12.2 Q 1 -14.2 10 -12.2" fill="none" stroke="#F0F8FF" strokeWidth="2.4" strokeLinecap="round" opacity="0.92" />
              <path d="M -8 -10 L 8 -10 L 13 -5 L -12 -5 Z" fill="#BFDBFE" stroke="#1B1E23" strokeWidth="0.9" />
              <path d="M -17 -2 Q -10 2 -3 -2" fill="none" stroke="#F59E0B" strokeWidth="2.4" strokeLinecap="round" />
              <path d="M 8 -2 Q 14 2 20 -2" fill="none" stroke="#EA580C" strokeWidth="2.4" strokeLinecap="round" />
              <circle cx={-12} cy={4} r={4.5} fill="#18181B" stroke="#E5E7EB" strokeWidth="1.2" />
              <circle cx={12} cy={4} r={4.5} fill="#18181B" stroke="#E5E7EB" strokeWidth="1.2" />
            </g>
            <g transform={`translate(${dhol1.x}, ${dhol1.y})`}>
              <CharacterSprite styleInfo={deriveCharacterStyle("dhol-1")} scale={1.15} facing="right" pose="stand" laughing />
            </g>
            <g transform={`translate(${dhol2.x}, ${dhol2.y})`}>
              <CharacterSprite styleInfo={deriveCharacterStyle("dhol-2")} scale={1.15} facing="left" pose="stand" laughing />
            </g>
            {!reducedMotion && (
              <SpeechBubble x={dhol1.x} y={dhol1.y - 34} text="Balle Balle! ♪" tone="laugh" durationSec={8} delaySec={-4} />
            )}
          </g>
        );
      })()}

      {/* Footprints in the fresh snow from Vintage Car & Chai Bazaar toward Entrance */}
      <g opacity="0.58">
        {Array.from({ length: 8 }, (_, fi) => {
          const t = fi / 7;
          const gx = carX - 1.2 + (entCenter + 1.4 - (carX - 1.2)) * t;
          const gy = carY - 0.6 + (H + 2.2 - (carY - 0.6)) * t + (fi % 2 === 0 ? 0.16 : -0.16);
          const fp = projectPoint(iso, gx, gy, 0);
          return <ellipse key={`fp-car-${fi}`} cx={fp.x} cy={fp.y} rx={2.8} ry={1.7} fill="#647E9E" />;
        })}
        {Array.from({ length: 7 }, (_, fi) => {
          const t = fi / 6;
          const gx = -1.6 + (entCenter - 2.6 - -1.6) * t;
          const gy = chaiY + 2.4 + (H + 2.8 - (chaiY + 2.4)) * t + (fi % 2 === 0 ? 0.15 : -0.15);
          const fp = projectPoint(iso, gx, gy, 0);
          return <ellipse key={`fp-chai-${fi}`} cx={fp.x} cy={fp.y} rx={2.6} ry={1.6} fill="#647E9E" />;
        })}
      </g>

      {/* Charming Winter-Shaadi Snowman with Maroon/Marigold Scarf near South-West Entrance */}
      {(() => {
        const sm = projectPoint(iso, entCenter - 7.6, H + 3.0, 0);
        return (
          <g transform={`translate(${sm.x}, ${sm.y}) scale(1.18)`}>
            <ellipse cx={2} cy={6} rx={12} ry={5.5} fill="#070E1A" opacity="0.4" />
            <circle cx={0} cy={-1} r={9.5} fill="#F4F9FF" stroke="#94A3B8" strokeWidth="1" />
            <circle cx={0} cy={-12} r={6.8} fill="#F8FBFF" stroke="#94A3B8" strokeWidth="0.95" />
            <circle cx={0} cy={-20.5} r={4.8} fill="#FFFFFF" stroke="#94A3B8" strokeWidth="0.9" />
            {/* Maroon & Gold Shaadi Scarf */}
            <path d="M -5.2 -16.2 Q 0 -14.2 5.2 -16.2" fill="none" stroke="#9F1239" strokeWidth="3.2" strokeLinecap="round" />
            <path d="M 3.2 -15.6 L 5.6 -9.8" stroke="#9F1239" strokeWidth="2.8" strokeLinecap="round" />
            <path d="M 3.2 -15.6 L 5.6 -9.8" stroke="#FBBF24" strokeWidth="1" strokeDasharray="1.8 1.8" strokeLinecap="round" />
            {/* Carrot nose, coal eyes & top hat */}
            <circle cx={-1.8} cy={-21.5} r={0.9} fill="#0F172A" />
            <circle cx={1.8} cy={-21.5} r={0.9} fill="#0F172A" />
            <polygon points="0,-20.2 5.2,-19.2 0,-18.8" fill="#EA580C" />
            <circle cx={0} cy={-11.5} r={1} fill="#334155" />
            <circle cx={0} cy={-7.5} r={1} fill="#334155" />
            <rect x={-5.8} y={-25.5} width={11.6} height={1.8} rx={0.8} fill="#1E293B" />
            <rect x={-3.6} y={-30.8} width={7.2} height={5.6} rx={0.9} fill="#1E293B" />
            <rect x={-3.6} y={-26.6} width={7.2} height={1.4} fill="#F59E0B" />
          </g>
        );
      })()}

      {/* Glowing Garden Lanterns along Dark Entrance Walkway */}
      {[1.8, 4.0, 6.2].map((dy, i) => (
        <g key={i}>
          {[-1, 1].map((side) => {
            const p = projectPoint(iso, entCenter + side * (entHalf * 0.8 + 0.35), H + dy, 0.6);
            const base = projectPoint(iso, entCenter + side * (entHalf * 0.8 + 0.35), H + dy, 0);
            return (
              <g key={side}>
                <circle cx={p.x} cy={p.y} r={34} fill="url(#winter-lantern-warm)" className="anim-diya" />
                <line x1={base.x} y1={base.y} x2={p.x} y2={p.y} stroke="#1B1E23" strokeWidth="2" />
                <circle cx={p.x} cy={p.y} r={4.5} fill="#FEF08A" stroke="#92400E" strokeWidth="1.1" />
              </g>
            );
          })}
        </g>
      ))}

      {/* Dark Winter Evergreen Pines with Crisp Snow Caps */}
      {exteriorTrees.map((t, idx) => {
        const p = projectPoint(iso, t.gx, t.gy, 0);
        if (t.kind === "bush") {
          return (
            <g key={idx} transform={`translate(${p.x}, ${p.y}) scale(${t.s})`}>
              <ellipse cx={2} cy={4} rx={17} ry={9.5} fill="#070E1A" opacity="0.45" />
              <ellipse cx={0} cy={0} rx={15} ry={10.5} fill="#1E3F3C" stroke="#0F172A" strokeWidth="1.2" />
              <ellipse cx={-4} cy={-4} rx={9} ry={5.2} fill="#E2EEF9" opacity="0.88" />
            </g>
          );
        }
        return (
          <g key={idx} transform={`translate(${p.x}, ${p.y}) scale(${t.s})`}>
            <ellipse cx={3} cy={7} rx={20} ry={10.5} fill="#070E1A" opacity="0.45" />
            <circle cx={-8.5} cy={-6} r={13} fill="#1B3A37" stroke="#0F172A" strokeWidth="1.2" />
            <circle cx={8.5} cy={-5} r={12} fill="#173330" stroke="#0F172A" strokeWidth="1.2" />
            <circle cx={0} cy={-15} r={14} fill="#224743" stroke="#0F172A" strokeWidth="1.2" />
            <path d="M -10 -19 Q -2 -28 9 -19 Q 3 -12 -10 -19 Z" fill="#F4F9FF" opacity="0.96" />
            <path d="M -17 -9 Q -9 -15 -3 -9 Q -9 -5 -17 -9 Z" fill="#E6F2FC" opacity="0.9" />
            <path d="M 3 -8 Q 10 -14 17 -8 Q 10 -4 3 -8 Z" fill="#E6F2FC" opacity="0.88" />
            {/* Festive Winter Christmas Baubles & Warm Lights */}
            <circle cx={-6} cy={-5} r={1.8} fill="#DC2626" />
            <circle cx={6} cy={-4} r={1.8} fill="#FBBF24" />
            <circle cx={0} cy={-12} r={1.8} fill="#FEF08A" className="anim-diya" />
            <circle cx={0} cy={-26} r={2.2} fill="#FDE047" />
          </g>
        );
      })}

      {/* Warm Glowing Fairy-Light String Garlands */}
      {isIso &&
        fairySpans.map(([x1, y1, x2, y2, z], idx) => {
          const a = projectPoint(iso, x1, y1, z);
          const b = projectPoint(iso, x2, y2, z);
          const mx = (a.x + b.x) / 2;
          const my = (a.y + b.y) / 2 + 16;
          return (
            <g key={idx}>
              <path d={`M ${a.x} ${a.y} Q ${mx} ${my} ${b.x} ${b.y}`} fill="none" stroke="#94A3B8" strokeWidth="1" opacity="0.65" />
              {[0.2, 0.4, 0.6, 0.8].map((t, bi) => {
                const u = 1 - t;
                const bx = u * u * a.x + 2 * u * t * mx + t * t * b.x;
                const by = u * u * a.y + 2 * u * t * my + t * t * b.y;
                return (
                  <g key={bi}>
                    <circle cx={bx} cy={by} r={9} fill="#FBBF24" opacity="0.22" />
                    <circle cx={bx} cy={by} r={3.0} fill="#FEF08A" stroke="#D97706" strokeWidth="0.7" className="anim-diya" />
                  </g>
                );
              })}
            </g>
          );
        })}

      {/* Full-viewport snowfall is rendered in a lightweight GPU-composited layer in VenueDiorama */}
    </g>
  );
};

export const ExteriorScene = React.memo(ExteriorSceneInner);
