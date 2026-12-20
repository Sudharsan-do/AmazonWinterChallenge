import React, { useEffect, useMemo, useState } from "react";
import type { ClassifiedTable, Guest, SeatingPlan } from "../../types/wedding";
import { type IsoConfig, projectPoint } from "./isoProjection";
import { computeTableSeatLayout } from "./TableNode";
import { CharacterSprite, deriveCharacterStyle, SpeechBubble } from "./StorybookCharacters";

interface AmbientWalkerSpec {
  id: string;
  waypoints: Array<[number, number]>;
  periodSec: number;
  phaseOffset: number;
  color: string;
  isServer?: boolean;
  isChild?: boolean;
  isElder?: boolean;
  bubbleText?: string;
}

interface AmbientWorldActorsProps {
  width: number;
  height: number;
  tableRadius: number;
  iso: IsoConfig;
  classifiedTables: ClassifiedTable[];
  guests: Guest[];
  activePlan: SeatingPlan | null | undefined;
  reducedMotion: boolean;
}

/**
 * Renders living, repetitive ambient characters in the hallways, buffet aisle,
 * and garden paths, plus cycling talking/laughing speech bubbles above conversing pairs.
 */
export const AmbientWorldActors: React.FC<AmbientWorldActorsProps> = ({
  width,
  height,
  tableRadius,
  iso,
  classifiedTables,
  guests,
  activePlan,
  reducedMotion,
}) => {
  const [nowSec, setNowSec] = useState<number>(0);

  // Smooth ~30fps requestAnimationFrame loop isolated strictly to AmbientWorldActors (zero parent re-renders)
  useEffect(() => {
    if (reducedMotion) return;
    let rafId = 0;
    let lastDraw = 0;

    const tick = (ts: number) => {
      if (ts - lastDraw >= 33) {
        lastDraw = ts;
        setNowSec(ts / 1000);
      }
      rafId = requestAnimationFrame(tick);
    };
    rafId = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(rafId);
  }, [reducedMotion]);

  const W = width;
  const H = height;
  const cx = W / 2;

  const hallwayWalkers: AmbientWalkerSpec[] = useMemo(
    () => [
      // Couple strolling calmly up & down the wide central royal carpet
      {
        id: "hall-couple-a",
        waypoints: [
          [cx - 0.8, H - 3.0],
          [cx - 0.8, 7.2],
          [cx + 0.3, 7.2],
          [cx + 0.3, H - 3.0],
        ],
        periodSec: 48,
        phaseOffset: 0.1,
        color: "#9B2C3E",
        bubbleText: "So lovely!",
      },
      {
        id: "hall-couple-b",
        waypoints: [
          [cx + 0.2, H - 2.8],
          [cx + 0.2, 7.4],
          [cx + 1.2, 7.4],
          [cx + 1.2, H - 2.8],
        ],
        periodSec: 48,
        phaseOffset: 0.1,
        color: "#1E3A5F",
      },
      // Chai & sweets server looping strictly along wide interior East aisles (x = 45.8 is well clear of cols & walls)
      {
        id: "server-chai-1",
        waypoints: [
          [W - 6.2, 7.2],
          [cx + 2.0, 7.2],
          [cx + 2.0, 21.6],
          [W - 6.2, 21.6],
        ],
        periodSec: 52,
        phaseOffset: 0.35,
        color: "#F3E8D2",
        isServer: true,
        bubbleText: "Masala Chai!",
      },
      // Second server tending the West wing wide aisles (x = 6.2 is exact midpoint between cols 0 & 1)
      {
        id: "server-sweet-2",
        waypoints: [
          [6.2, 7.2],
          [cx - 2.0, 7.2],
          [cx - 2.0, 28.8],
          [6.2, 28.8],
        ],
        periodSec: 56,
        phaseOffset: 0.72,
        color: "#F3E8D2",
        isServer: true,
      },
      // Cousins strolling along center plaza between rows 2 and 3
      {
        id: "hall-cousin-1",
        waypoints: [
          [cx - 3.6, 7.2],
          [cx + 3.6, 7.2],
          [cx + 3.6, 14.4],
          [cx - 3.6, 14.4],
        ],
        periodSec: 36,
        phaseOffset: 0.5,
        color: "#BE185D",
        bubbleText: "Ha ha!",
      },
      // Playful child walking inside the open South foyer carpet
      {
        id: "foyer-kid",
        waypoints: [
          [cx - 1.8, H - 1.8],
          [cx + 1.8, H - 1.8],
          [cx + 1.5, H - 4.4],
          [cx - 1.5, H - 4.4],
        ],
        periodSec: 18,
        phaseOffset: 0.2,
        color: "#D97706",
        isChild: true,
        bubbleText: "Whee!",
      },
      // Exterior guests walking exclusively outside along the lit stone entrance driveway
      {
        id: "garden-guest-1",
        waypoints: [
          [cx - 1.1, H + 6.6],
          [cx - 1.1, H + 1.6],
          [cx + 1.1, H + 1.6],
          [cx + 1.1, H + 6.6],
        ],
        periodSec: 26,
        phaseOffset: 0.0,
        color: "#0F766E",
        bubbleText: "Namaste!",
      },
      // Guest strolling exclusively OUTSIDE perimeter garden path from Chai Bazaar to Entrance (never touches walls!)
      {
        id: "chai-stall-stroll",
        waypoints: [
          [-4.2, H * 0.68],
          [-4.2, H + 3.2],
          [cx - 3.6, H + 3.2],
          [-4.2, H + 3.2],
        ],
        periodSec: 52,
        phaseOffset: 0.6,
        color: "#6D28D9",
        bubbleText: "Warm chai!",
      },
    ],
    [W, H, cx]
  );

  // Sample real seated neighbor pairs across tables for laughing/talking speech bubbles
  const tableConversationSpots = useMemo(() => {
    if (!activePlan) return [];
    const guestById = new Map(guests.map((g) => [g.guest_id, g]));
    const byTable = new Map<string, Guest[]>();
    for (const [gid, tid] of Object.entries(activePlan.assignments)) {
      const g = guestById.get(gid);
      if (!g) continue;
      const arr = byTable.get(tid) ?? [];
      arr.push(g);
      byTable.set(tid, arr);
    }

    const lines = [
      { text: "Ha ha ha!", tone: "laugh" as const },
      { text: "Wah, delicious!", tone: "chat" as const },
      { text: "Mubarak!", tone: "warm" as const },
      { text: "Hehe!", tone: "laugh" as const },
      { text: "Such a lovely hall!", tone: "chat" as const },
      { text: "Cheers!", tone: "laugh" as const },
    ];

    const spots: Array<{
      key: string;
      x: number;
      y: number;
      text: string;
      tone: "laugh" | "chat" | "warm";
      delaySec: number;
    }> = [];

    // Pick 8 spaced-out tables so speech bubbles dot the 40-table hall cleanly without clutter
    const candidateTables = classifiedTables.filter((_, idx) => idx % 5 === 1).slice(0, 8);
    candidateTables.forEach((t, idx) => {
      const tg = byTable.get(t.table_id) ?? [];
      if (tg.length < 2) return;
      const { slots } = computeTableSeatLayout(t, tg, iso, tableRadius);
      const occupied = slots.filter((s) => s.guest !== null);
      if (occupied.length === 0) return;
      const chosen = occupied[(idx * 3) % occupied.length];
      const msg = lines[idx % lines.length];
      spots.push({
        key: `tbl-talk-${t.table_id}`,
        x: chosen.screenX,
        y: chosen.screenY - 26,
        text: msg.text,
        tone: msg.tone,
        delaySec: -(idx * 1.7),
      });
    });

    return spots;
  }, [activePlan, classifiedTables, guests, iso, tableRadius]);

  // Constant-velocity arc-length loop interpolation so walkers stroll smoothly without sprinting/freezing
  const evalLoop = (waypoints: Array<[number, number]>, u: number) => {
    const n = waypoints.length;
    const lengths: number[] = [];
    let totalLen = 0;
    for (let i = 0; i < n; i++) {
      const a = waypoints[i];
      const b = waypoints[(i + 1) % n];
      const segLen = Math.max(0.001, Math.hypot(b[0] - a[0], b[1] - a[1]));
      lengths.push(segLen);
      totalLen += segLen;
    }
    let targetDist = u * totalLen;
    let segIdx = 0;
    while (segIdx < n - 1 && targetDist > lengths[segIdx]) {
      targetDist -= lengths[segIdx];
      segIdx++;
    }
    const localT = targetDist / lengths[segIdx];
    const a = waypoints[segIdx];
    const b = waypoints[(segIdx + 1) % n];
    return {
      gx: a[0] + (b[0] - a[0]) * localT,
      gy: a[1] + (b[1] - a[1]) * localT,
      dx: b[0] - a[0],
      dy: b[1] - a[1],
    };
  };

  return (
    <g className="pointer-events-none select-none">
      {/* Seated Table Laughing & Talking Speech Bubbles */}
      {!reducedMotion &&
        tableConversationSpots.map((sp) => (
          <SpeechBubble
            key={sp.key}
            x={sp.x}
            y={sp.y}
            text={sp.text}
            tone={sp.tone}
            durationSec={10.5}
            delaySec={sp.delaySec}
          />
        ))}

      {/* Buffet & Foyer Standing Minglers (holding teacup, gesturing, laughing) */}
      {[
        { gx: W * 0.71, gy: 1.75, facing: "left" as const, id: "buffet-m1", prop: "teacup" as const, laugh: true, bubble: "So tasty!" },
        { gx: W * 0.74, gy: 2.0, facing: "right" as const, id: "buffet-m2", prop: "none" as const, laugh: false },
        { gx: cx - 2.6, gy: H - 2.4, facing: "right" as const, id: "foyer-m1", prop: "purse" as const, laugh: true, bubble: "Welcome!" },
      ].map((st, idx) => {
        const pt = projectPoint(iso, st.gx, st.gy, 0);
        return (
          <g key={st.id}>
            <g transform={`translate(${pt.x}, ${pt.y})`}>
              <CharacterSprite
                styleInfo={deriveCharacterStyle(st.id, { prop: st.prop })}
                scale={1.06}
                facing={st.facing}
                pose="stand"
                laughing={st.laugh}
              />
            </g>
            {!reducedMotion && st.bubble && (
              <SpeechBubble
                x={pt.x}
                y={pt.y - 28}
                text={st.bubble}
                tone="chat"
                durationSec={9}
                delaySec={-(idx * 3.1)}
              />
            )}
          </g>
        );
      })}

      {/* Repetitive Ambient Walkers in Hallways & Exterior Paths */}
      {hallwayWalkers.map((wk, idx) => {
        const u = ((nowSec / wk.periodSec + wk.phaseOffset) % 1 + 1) % 1;
        const pos = evalLoop(wk.waypoints, u);
        const pt = projectPoint(iso, pos.gx, pos.gy, 0);
        const screenNext = projectPoint(iso, pos.gx + pos.dx * 0.1, pos.gy + pos.dy * 0.1, 0);
        const facing: "left" | "right" = screenNext.x < pt.x ? "left" : "right";
        const styleInfo = deriveCharacterStyle(wk.id, {
          overrideColor: wk.color,
          isServer: wk.isServer,
          isChild: wk.isChild,
          isElder: wk.isElder,
        });

        return (
          <g key={wk.id}>
            <g transform={`translate(${pt.x}, ${pt.y})`}>
              <CharacterSprite
                styleInfo={styleInfo}
                scale={1.06}
                facing={facing}
                pose={reducedMotion ? "stand" : "walk"}
                walkPhase={nowSec * 5.8 + idx * 1.4}
                laughing={idx % 2 === 1}
              />
            </g>
            {!reducedMotion && wk.bubbleText && (
              <SpeechBubble
                x={pt.x}
                y={pt.y - 28}
                text={wk.bubbleText}
                tone={wk.bubbleText.includes("Ha") ? "laugh" : "chat"}
                durationSec={8.5}
                delaySec={-(idx * 2.1)}
              />
            )}
          </g>
        );
      })}
    </g>
  );
};
