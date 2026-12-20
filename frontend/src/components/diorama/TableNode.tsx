import React from "react";
import type { ClassifiedTable, EnvThresholds, Guest, GuestMoveDiff } from "../../types/wedding";
import { guestGroupColor, initials } from "../../utils/formatters";
import {
  type IsoConfig,
  projectFloorCircleRadii,
  projectPoint,
} from "./isoProjection";
import { CharacterSprite, deriveCharacterStyle } from "./StorybookCharacters";

function hexToRgb(hex: string): [number, number, number] {
  const clean = hex.replace("#", "");
  return [
    parseInt(clean.slice(0, 2), 16),
    parseInt(clean.slice(2, 4), 16),
    parseInt(clean.slice(4, 6), 16),
  ];
}

function lerpHex(a: string, b: string, t: number): string {
  const clamped = Math.max(0, Math.min(1, t));
  const [r1, g1, b1] = hexToRgb(a);
  const [r2, g2, b2] = hexToRgb(b);
  const r = Math.round(r1 + (r2 - r1) * clamped);
  const g = Math.round(g1 + (g2 - g1) * clamped);
  const bl = Math.round(b1 + (b2 - b1) * clamped);
  return `#${r.toString(16).padStart(2, "0")}${g.toString(16).padStart(2, "0")}${bl.toString(16).padStart(2, "0")}`;
}

export function thermalFloorColor(tempC: number, thresholds?: EnvThresholds): string {
  const d = thresholds?.draught_temp_c ?? 19.2;
  const ind = thresholds?.indoor_target_c ?? 22.5;
  if (tempC <= d) {
    return lerpHex("#60A5FA", "#94A3B8", (tempC - (d - 4.5)) / 4.5);
  }
  if (tempC <= ind) {
    return lerpHex("#FDE68A", "#F59E0B", (tempC - d) / Math.max(0.2, ind - d));
  }
  return lerpHex("#F59E0B", "#EA580C", (tempC - ind) / 2.2);
}

function getContinuousTablePalette(
  tempC: number,
  effectiveEnv: ClassifiedTable["effective_env"],
  thresholds?: EnvThresholds
) {
  const d = thresholds?.draught_temp_c ?? 19.2;
  const ind = thresholds?.indoor_target_c ?? 22.5;

  if (tempC <= d) {
    const u = (tempC - (d - 4.5)) / 4.5;
    return {
      aura: lerpHex("#60A5FA", "#94A3B8", u),
      auraOp: 0.30,
      skirtFill: lerpHex("#93C5FD", "#CBD5E1", u),
      clothFill: lerpHex("#DBEAFE", "#E2E8F0", u),
      trimStroke: "#475569",
      dotColor: "#475569",
    };
  }
  if (tempC <= ind) {
    const u = (tempC - d) / Math.max(0.2, ind - d);
    return {
      aura: lerpHex("#F59E0B", "#EA580C", u * 0.45),
      auraOp: 0.28 + u * 0.08,
      skirtFill: lerpHex("#FCD34D", "#F59E0B", u * 0.65),
      clothFill: lerpHex("#FEF3C7", "#FDE047", u * 0.8),
      trimStroke: "#B45309",
      dotColor: "#D97706",
    };
  }
  const u = Math.min(1, (tempC - ind) / 2.0);
  return {
    aura: lerpHex("#F59E0B", "#EA580C", 0.45 + u * 0.45),
    auraOp: 0.36 + u * 0.06,
    skirtFill: lerpHex("#F59E0B", "#EA580C", u * 0.55),
    clothFill: lerpHex("#FDE047", "#FCD34D", u),
    trimStroke: effectiveEnv === "warm" ? "#9A3412" : "#B45309",
    dotColor: "#EA580C",
  };
}

export interface SeatSlotProjected {
  key: string;
  theta: number;
  screenX: number;
  screenY: number;
  relX: number;
  relY: number;
  plateRelX: number;
  plateRelY: number;
  guest: Guest | null;
  isWheelchairBay: boolean;
  thetaStart?: number;
  thetaEnd?: number;
}

/**
 * Compute deterministic 2D/2.5D projected positions for every seat & 2-seat wheelchair bay
 * around an isometric or top-down round dining table.
 */
export function computeTableSeatLayout(
  table: ClassifiedTable,
  guestsAtTable: Guest[],
  iso: IsoConfig,
  tableRadius: number
): {
  centerScreen: { x: number; y: number };
  topScreen: { x: number; y: number };
  rx: number;
  ry: number;
  seatRx: number;
  seatRy: number;
  seatsUsed: number;
  wheelchairCount: number;
  slots: SeatSlotProjected[];
} {
  const isIso = iso.mode === "isometric";
  const tableHeightZ = isIso ? 0.42 : 0;
  const centerScreen = projectPoint(iso, table.x, table.y, 0);
  const topScreen = projectPoint(iso, table.x, table.y, tableHeightZ);

  const { rx, ry } = projectFloorCircleRadii(iso, tableRadius);
  const seatGridR = tableRadius + 0.38;
  const plateGridR = tableRadius - 0.24;
  const { rx: seatRx, ry: seatRy } = projectFloorCircleRadii(iso, seatGridR);

  const orderedGuests = [...guestsAtTable].sort((a, b) => {
    if (a.wheelchair_required !== b.wheelchair_required) {
      return a.wheelchair_required ? -1 : 1;
    }
    return a.guest_id.localeCompare(b.guest_id);
  });

  const seatsUsed = orderedGuests.reduce((acc, g) => acc + (g.wheelchair_required ? 2 : 1), 0);
  const wheelchairCount = orderedGuests.filter((g) => g.wheelchair_required).length;
  const totalSlots = Math.max(table.capacity, seatsUsed, 1);

  const slots: SeatSlotProjected[] = [];
  let cursor = 0;

  const makeSlot = (
    key: string,
    theta: number,
    guest: Guest | null,
    isWc: boolean,
    thetaStart?: number,
    thetaEnd?: number
  ): SeatSlotProjected => {
    const gx = table.x + Math.cos(theta) * (isWc ? seatGridR + 0.08 : seatGridR);
    const gy = table.y + Math.sin(theta) * (isWc ? seatGridR + 0.08 : seatGridR);
    const seatAbs = projectPoint(iso, gx, gy, isIso ? 0.16 : 0);

    const pgx = table.x + Math.cos(theta) * plateGridR;
    const pgy = table.y + Math.sin(theta) * plateGridR;
    const plateAbs = projectPoint(iso, pgx, pgy, tableHeightZ);

    return {
      key,
      theta,
      screenX: seatAbs.x,
      screenY: seatAbs.y,
      relX: seatAbs.x - centerScreen.x,
      relY: seatAbs.y - centerScreen.y,
      plateRelX: plateAbs.x - topScreen.x,
      plateRelY: plateAbs.y - topScreen.y,
      guest,
      isWheelchairBay: isWc,
      thetaStart,
      thetaEnd,
    };
  };

  for (const g of orderedGuests) {
    if (g.wheelchair_required) {
      const t0 = (cursor / totalSlots) * Math.PI * 2;
      const t1 = ((cursor + 1) / totalSlots) * Math.PI * 2;
      const mid = ((cursor + 0.5) / totalSlots) * Math.PI * 2;
      slots.push(makeSlot(`guest-${g.guest_id}`, mid, g, true, t0, t1));
      cursor += 2;
    } else {
      const th = (cursor / totalSlots) * Math.PI * 2;
      slots.push(makeSlot(`guest-${g.guest_id}`, th, g, false));
      cursor += 1;
    }
  }

  let remainingAccBays = Math.max(0, table.accessible_seats - wheelchairCount);
  while (cursor < totalSlots) {
    if (remainingAccBays > 0 && cursor + 1 < totalSlots) {
      const t0 = (cursor / totalSlots) * Math.PI * 2;
      const t1 = ((cursor + 1) / totalSlots) * Math.PI * 2;
      const mid = ((cursor + 0.5) / totalSlots) * Math.PI * 2;
      slots.push(makeSlot(`empty-wc-${cursor}`, mid, null, true, t0, t1));
      cursor += 2;
      remainingAccBays -= 1;
    } else {
      const th = (cursor / totalSlots) * Math.PI * 2;
      slots.push(makeSlot(`empty-${cursor}`, th, null, false));
      cursor += 1;
    }
  }

  return {
    centerScreen,
    topScreen,
    rx,
    ry,
    seatRx,
    seatRy,
    seatsUsed,
    wheelchairCount,
    slots,
  };
}

interface TableNodeProps {
  table: ClassifiedTable;
  iso: IsoConfig;
  tableRadius: number;
  thresholds?: EnvThresholds;
  guestsAtTable: Guest[];
  isSelected: boolean;
  isTableHovered?: boolean;
  isSearchHighlighted: boolean;
  highlightedGuestId: string | null;
  hoveredGuestId: string | null;
  animatingGuestIds: Set<string>;
  venueEditMode: boolean;
  isTableDragActive?: boolean;
  isTableDragBlocked?: boolean;
  isBlockingObstacle?: boolean;
  draggingGuestId: string | null;
  isDropHovered: boolean;
  proposalDiffsForTable?: GuestMoveDiff[];
  onSelectTable: (tableId: string) => void;
  onSelectGuest: (guestId: string, tableId: string) => void;
  onHoverGuest: (guest: Guest | null, tableId: string | null) => void;
  onHoverTable?: (tableId: string | null) => void;
  onStartGuestDrag: (
    guestId: string,
    fromTableId: string,
    e: React.MouseEvent<SVGGElement>
  ) => void;
  onDropOnTable: (tableId: string) => void;
  onManualMoveGuestDrop?: (guestId: string, targetTableId: string) => void;
  onHoverDropTable: (tableId: string | null) => void;
  onStartTableDrag?: (tableId: string, e: React.MouseEvent<SVGGElement>) => void;
}

const TableNodeInner: React.FC<TableNodeProps> = ({
  table,
  iso,
  tableRadius,
  thresholds,
  guestsAtTable,
  isSelected,
  isTableHovered = false,
  isSearchHighlighted,
  highlightedGuestId,
  hoveredGuestId,
  animatingGuestIds,
  venueEditMode,
  isTableDragActive = false,
  isTableDragBlocked = false,
  isBlockingObstacle = false,
  draggingGuestId,
  isDropHovered,
  proposalDiffsForTable,
  onSelectTable,
  onSelectGuest,
  onHoverGuest,
  onHoverTable,
  onStartGuestDrag,
  onDropOnTable,
  onManualMoveGuestDrop,
  onHoverDropTable,
  onStartTableDrag,
}) => {
  const isIso = iso.mode === "isometric";
  const {
    centerScreen,
    topScreen,
    rx,
    ry,
    seatsUsed,
    wheelchairCount,
    slots,
  } = computeTableSeatLayout(table, guestsAtTable, iso, tableRadius);

  const dzPx = centerScreen.y - topScreen.y; // vertical screen lift of tabletop
  const isOverCap = seatsUsed > table.capacity;
  const isWcOver = wheelchairCount > table.accessible_seats;
  const hasDraughtViolation =
    table.effective_env === "draught" &&
    guestsAtTable.some((g) => g.draught_free_required);
  const hasAnyViolation = isOverCap || isWcOver || hasDraughtViolation;

  const envPalette = getContinuousTablePalette(
    table.effective_temp_c ?? 21.5,
    table.effective_env,
    thresholds
  );

  const addedCount =
    proposalDiffsForTable?.filter((d) => d.change_type === "added").length ?? 0;
  const movedInCount =
    proposalDiffsForTable?.filter((d) => d.change_type === "moved").length ?? 0;

  // Back-to-front depth sort for seats around the table
  const backSlots = slots
    .filter((s) => s.relY < 0)
    .sort((a, b) => a.relY - b.relY);
  const frontSlots = slots
    .filter((s) => s.relY >= 0)
    .sort((a, b) => a.relY - b.relY);

  const renderWcFloorArc = (theta0: number, theta1: number, filled: boolean) => {
    const p0 = projectPoint(
      iso,
      table.x + Math.cos(theta0) * (tableRadius + 0.32),
      table.y + Math.sin(theta0) * (tableRadius + 0.32),
      0
    );
    const p1 = projectPoint(
      iso,
      table.x + Math.cos(theta1) * (tableRadius + 0.32),
      table.y + Math.sin(theta1) * (tableRadius + 0.32),
      0
    );
    const dx0 = p0.x - centerScreen.x;
    const dy0 = p0.y - centerScreen.y;
    const dx1 = p1.x - centerScreen.x;
    const dy1 = p1.y - centerScreen.y;
    const mid = (theta0 + theta1) / 2;
    const pm = projectPoint(
      iso,
      table.x + Math.cos(mid) * (tableRadius + 0.36),
      table.y + Math.sin(mid) * (tableRadius + 0.36),
      0
    );
    const mx = pm.x - centerScreen.x;
    const my = pm.y - centerScreen.y;
    return (
      <path
        d={`M ${dx0} ${dy0} Q ${mx} ${my} ${dx1} ${dy1}`}
        fill="none"
        stroke="#0F766E"
        strokeWidth={filled ? 5.5 : 3.2}
        strokeDasharray={filled ? undefined : "3.5 2.5"}
        strokeLinecap="round"
        opacity={filled ? 0.85 : 0.6}
      />
    );
  };

  const renderSlot = (slot: SeatSlotProjected) => {
    const { guest, relX, relY, isWheelchairBay, thetaStart, thetaEnd } = slot;

    if (!guest) {
      return (
        <g key={slot.key}>
          {isWheelchairBay &&
            thetaStart !== undefined &&
            thetaEnd !== undefined &&
            renderWcFloorArc(thetaStart, thetaEnd, false)}
          <g transform={`translate(${relX}, ${relY})`}>
            {/* Empty hand-inked wooden chair */}
            <ellipse cx={0} cy={1.5} rx={4.2} ry={2.8} fill="#D6C4A8" stroke="#6E5A44" strokeWidth="0.9" />
            {isIso && (
              <path
                d="M -3.4 0 L -3.4 -4.5 Q 0 -6 3.4 -4.5 L 3.4 0"
                fill="#C4A882"
                stroke="#5C4A38"
                strokeWidth="0.85"
                opacity="0.85"
              />
            )}
          </g>
        </g>
      );
    }

    const isAnimating = animatingGuestIds.has(guest.guest_id);
    const isBeingDragged = draggingGuestId === guest.guest_id;
    const isHighlighted =
      highlightedGuestId === guest.guest_id || hoveredGuestId === guest.guest_id;
    const gColor = guestGroupColor(guest);

    // Choose realistic 2D human sitting angle based on seat position around the round table
    const absYRatio = Math.abs(relY) / Math.max(1, ry);
    const sitPose: "sit-front" | "sit-back" | "sit-side" =
      relY < 0 && absYRatio > 0.62
        ? "sit-front"
        : relY > 0 && absYRatio > 0.62
        ? "sit-back"
        : "sit-side";

    return (
      <g
        key={slot.key}
        opacity={isAnimating || isBeingDragged ? 0.2 : 1}
        style={{ pointerEvents: draggingGuestId ? "none" : undefined }}
        className={!venueEditMode ? "cursor-grab active:cursor-grabbing" : undefined}
        onMouseEnter={(e) => {
          e.stopPropagation();
          onHoverGuest(guest, table.table_id);
        }}
        onMouseLeave={(e) => {
          e.stopPropagation();
          onHoverGuest(null, null);
        }}
        onMouseDown={(e) => {
          if (!venueEditMode && e.button === 0) {
            e.stopPropagation();
            onStartGuestDrag(guest.guest_id, table.table_id, e);
          }
        }}
        onClick={(e) => {
          e.stopPropagation();
          onSelectGuest(guest.guest_id, table.table_id);
        }}
      >
        {isBeingDragged && (
          <circle
            cx={relX}
            cy={relY + 3}
            r={8.5}
            fill="#F59E0B"
            fillOpacity="0.18"
            stroke="#D97706"
            strokeWidth="1.5"
            strokeDasharray="3 2.5"
          />
        )}
        {isWheelchairBay &&
          thetaStart !== undefined &&
          thetaEnd !== undefined &&
          renderWcFloorArc(thetaStart, thetaEnd, true)}

        <g transform={`translate(${relX}, ${relY + 3})`}>
          {isIso ? (
            <g
              className={
                guest.guest_id.charCodeAt(guest.guest_id.length - 1) % 7 === 0
                  ? "anim-chat-bob"
                  : undefined
              }
              style={
                {
                  "--bob-dur": `${1.3 + (guest.guest_id.charCodeAt(guest.guest_id.length - 1) % 5) * 0.2}s`,
                  "--bob-delay": `-${(guest.guest_id.charCodeAt(guest.guest_id.length - 1) % 4) * 0.4}s`,
                } as React.CSSProperties
              }
            >
              <CharacterSprite
                styleInfo={deriveCharacterStyle(guest.guest_id, {
                  overrideColor: gColor,
                  isElder:
                    guest.draught_free_required ||
                    Boolean(guest.role_note && /grand|elder/i.test(guest.role_note)),
                  isChild: Boolean(guest.role_note && /child|flower|ring/i.test(guest.role_note)),
                })}
                scale={1.22}
                facing={relX > 0 ? "left" : "right"}
                pose={sitPose}
                laughing={guest.guest_id.charCodeAt(guest.guest_id.length - 1) % 2 === 0}
                wheelchair={isWheelchairBay}
                highlight={isHighlighted}
              />
            </g>
          ) : (
            <>
              {isHighlighted && <circle cx={0} cy={0} r={9.5} fill="#F59E0B" opacity="0.4" />}
              <circle
                cx={0}
                cy={0}
                r={isHighlighted ? 7.0 : 5.6}
                fill={gColor}
                stroke={isWheelchairBay ? "#0F766E" : "#15181E"}
                strokeWidth={isWheelchairBay ? 2.0 : 1.2}
              />
            </>
          )}

          {isHighlighted && (
            <g transform="translate(0, -32)">
              <rect x={-13} y={-5.5} width={26} height={10.5} rx={5} fill="#1B1E23" />
              <text x={0} y={1.8} textAnchor="middle" fontSize="6" fontWeight="700" fill="#FFFBEB">
                {initials(guest.name)}
              </text>
            </g>
          )}
        </g>
      </g>
    );
  };

  return (
    <g
      transform={`translate(${centerScreen.x}, ${centerScreen.y})`}
      className={venueEditMode ? "cursor-move" : "cursor-pointer"}
      onClick={(e) => {
        e.stopPropagation();
        if (!draggingGuestId) onSelectTable(table.table_id);
      }}
      onMouseDown={(e) => {
        if (venueEditMode && onStartTableDrag) {
          onStartTableDrag(table.table_id, e);
        }
      }}
      onMouseEnter={() => {
        if (draggingGuestId) onHoverDropTable(table.table_id);
        else onHoverTable?.(table.table_id);
      }}
      onMouseLeave={() => {
        if (draggingGuestId) onHoverDropTable(null);
        else onHoverTable?.(null);
      }}
      onMouseUp={(e) => {
        if (draggingGuestId) {
          e.stopPropagation();
          onDropOnTable(table.table_id);
        }
      }}
      onDragOver={(e) => {
        if (!venueEditMode) {
          e.preventDefault();
          onHoverDropTable(table.table_id);
        }
      }}
      onDragLeave={() => onHoverDropTable(null)}
      onDrop={(e) => {
        e.preventDefault();
        e.stopPropagation();
        const gid = e.dataTransfer.getData("text/guest-id");
        const fromTid = e.dataTransfer.getData("text/from-table");
        onHoverDropTable(null);
        if (gid && fromTid !== table.table_id) {
          onManualMoveGuestDrop?.(gid, table.table_id);
        }
      }}
    >
      {/* Environmental watercolour wash beneath the table */}
      <ellipse
        cx={0}
        cy={1}
        rx={rx + 22}
        ry={ry + 15}
        fill={envPalette.aura}
        opacity={isSelected || isSearchHighlighted ? 0.36 : envPalette.auraOp}
      />

      {/* Table Drag & Drop Mode Grab & Exclusion Ring */}
      {venueEditMode && !draggingGuestId && (
        <ellipse
          cx={0}
          cy={0}
          rx={rx + (isTableDragActive ? 22 : 18)}
          ry={ry + (isTableDragActive ? 15 : 12)}
          fill={isBlockingObstacle || isTableDragBlocked ? "#DC2626" : "#0284C7"}
          fillOpacity={isBlockingObstacle || isTableDragBlocked ? 0.16 : isTableDragActive ? 0.12 : 0.05}
          stroke={isBlockingObstacle || isTableDragBlocked ? "#DC2626" : "#0284C7"}
          strokeWidth={isTableDragActive || isBlockingObstacle ? 2.6 : 1.5}
          strokeDasharray={isTableDragActive ? undefined : "4.5 3.5"}
          opacity={isTableDragActive || isBlockingObstacle ? 0.95 : 0.72}
          className="pointer-events-none"
        />
      )}

      {/* Drop target ring while dragging */}
      {(draggingGuestId || isDropHovered) && (
        <g className="pointer-events-none">
          <ellipse
            cx={0}
            cy={0}
            rx={rx + (isDropHovered ? 24 : 20)}
            ry={ry + (isDropHovered ? 17 : 14)}
            fill={isDropHovered ? "#10B981" : "none"}
            fillOpacity={isDropHovered ? 0.16 : 0}
            stroke={isDropHovered ? "#059669" : "#D97706"}
            strokeWidth={isDropHovered ? 3.5 : 1.5}
            strokeDasharray={isDropHovered ? undefined : "5 3.5"}
            opacity={isDropHovered ? 0.98 : 0.45}
          />
          {isDropHovered && (
            <g transform={`translate(0, ${-(ry + 27)})`}>
              <rect
                x={-34}
                y={-8}
                width={68}
                height={15}
                rx={7.5}
                fill="#065F46"
                stroke="#A7F3D0"
                strokeWidth="1.2"
              />
              <text
                x={0}
                y={2.5}
                textAnchor="middle"
                fontSize="7.4"
                fontWeight="700"
                fill="#ECFDF5"
              >
                Drop → T{table.table_number}
              </text>
            </g>
          )}
        </g>
      )}

      {/* Selection / hover / search / conflict highlight halo */}
      {(isSelected || isTableHovered || isSearchHighlighted || hasAnyViolation) && (
        <ellipse
          cx={0}
          cy={0}
          rx={rx + 17}
          ry={ry + 12}
          fill="none"
          stroke={
            hasAnyViolation
              ? "#DC2626"
              : isSearchHighlighted
              ? "#EA580C"
              : isSelected
              ? "#581124"
              : "#C99A3B"
          }
          strokeWidth={isSelected || hasAnyViolation ? 2.6 : 2}
          strokeDasharray={isTableHovered && !isSelected && !hasAnyViolation ? "4 2.5" : undefined}
        />
      )}

      {/* Soft table ground shadow */}
      <ellipse cx={2} cy={3} rx={rx + 2} ry={ry + 2} fill="#5C4A38" opacity="0.18" />

      {/* Back-half seats (behind tablecloth rim) */}
      {backSlots.map(renderSlot)}

      {/* Isometric Draped Tablecloth Cylinder Skirt with Pleats & Gold Rim */}
      {isIso && dzPx > 0 && (
        <g>
          <path
            d={`
              M ${-rx} ${-dzPx}
              L ${-rx} 0
              A ${rx} ${ry} 0 0 0 ${rx} 0
              L ${rx} ${-dzPx}
              Z
            `}
            fill={envPalette.skirtFill}
            stroke="#4A3728"
            strokeWidth="1.25"
          />
          {/* Subtle cloth drape folds */}
          {[-0.58, -0.22, 0.22, 0.58].map((frac, idx) => (
            <line
              key={idx}
              x1={rx * frac}
              y1={-dzPx + ry * Math.sqrt(Math.max(0, 1 - frac * frac)) * 0.92}
              x2={rx * frac}
              y2={ry * Math.sqrt(Math.max(0, 1 - frac * frac)) * 0.95}
              stroke="#4A3728"
              strokeWidth="0.7"
              opacity="0.24"
            />
          ))}
          {/* Gold embroidered hem along tablecloth drape */}
          <path
            d={`M ${-rx + 1.5} -1.8 A ${rx} ${ry} 0 0 0 ${rx - 1.5} -1.8`}
            fill="none"
            stroke="#E5B95C"
            strokeWidth="1.15"
            strokeDasharray="3.2 1.8"
            opacity="0.85"
          />
        </g>
      )}

      {/* Tabletop Surface */}
      <g transform={`translate(0, ${-dzPx})`}>
        <ellipse
          cx={0}
          cy={0}
          rx={rx}
          ry={ry}
          fill={envPalette.clothFill}
          stroke={hasAnyViolation ? "#DC2626" : "#4A3728"}
          strokeWidth={isSelected ? 2.1 : 1.4}
        />
        {/* Satin ribbon cross-runner & double embroidered border */}
        <line x1={-rx + 3} y1={0} x2={rx - 3} y2={0} stroke={envPalette.trimStroke} strokeOpacity="0.16" strokeWidth="4.2" />
        <line x1={0} y1={-ry + 2} x2={0} y2={ry - 2} stroke={envPalette.trimStroke} strokeOpacity="0.16" strokeWidth="5.2" />
        <ellipse
          cx={0}
          cy={0}
          rx={Math.max(4, rx - 3.6)}
          ry={Math.max(3, ry - 2.3)}
          fill="none"
          stroke={envPalette.trimStroke}
          strokeOpacity="0.52"
          strokeWidth="1.1"
          strokeDasharray="3.5 2.2"
        />
        <ellipse
          cx={0}
          cy={0}
          rx={Math.max(3, rx - 7.5)}
          ry={Math.max(2, ry - 5)}
          fill="none"
          stroke="#C99A3B"
          strokeOpacity="0.45"
          strokeWidth="0.8"
        />

        {/* Brass-rimmed Thali plates & katori bowls */}
        {slots.map((slot) => (
          <g key={`plate-${slot.key}`} opacity={slot.guest ? 0.96 : 0.48}>
            <ellipse
              cx={slot.plateRelX}
              cy={slot.plateRelY}
              rx={slot.isWheelchairBay ? 3.8 : 3.2}
              ry={slot.isWheelchairBay ? 2.5 : 2.1}
              fill="#FFFDF8"
              stroke="#C99A3B"
              strokeWidth="0.9"
            />
            <ellipse
              cx={slot.plateRelX}
              cy={slot.plateRelY}
              rx={slot.isWheelchairBay ? 2.1 : 1.7}
              ry={slot.isWheelchairBay ? 1.4 : 1.1}
              fill="none"
              stroke="#E5B95C"
              strokeWidth="0.55"
            />
          </g>
        ))}

        {/* Shaadi Marigold, Crimson Rose & Winter Holly Centerpiece with Brass Diya */}
        <ellipse cx={0} cy={0.3} rx={7.0} ry={4.5} fill="#D97706" opacity="0.22" />
        <ellipse cx={0} cy={0} rx={6.4} ry={4.2} fill="#FEF3C7" stroke="#92400E" strokeWidth="0.95" />
        {/* Evergreen holly sprigs */}
        <ellipse cx={-4.0} cy={-0.3} rx={2.2} ry={1.1} fill="#15803D" opacity="0.85" />
        <ellipse cx={4.0} cy={-0.3} rx={2.2} ry={1.1} fill="#15803D" opacity="0.85" />
        {/* Marigolds & roses */}
        <circle cx={-2.3} cy={-1.7} r={2.2} fill="#F59E0B" stroke="#92400E" strokeWidth="0.4" />
        <circle cx={2.4} cy={-1.5} r={2.1} fill="#EA580C" stroke="#92400E" strokeWidth="0.4" />
        <circle cx={0} cy={-3.1} r={2.3} fill="#FBBF24" stroke="#92400E" strokeWidth="0.4" />
        <circle cx={-0.2} cy={-0.9} r={1.85} fill="#BE185D" opacity="0.92" />
        <circle cx={-3.8} cy={0.5} r={0.7} fill="#DC2626" />
        <circle cx={3.8} cy={0.5} r={0.7} fill="#DC2626" />
        {table.effective_env === "warm" && (
          <g>
            <circle cx={0} cy={-4.6} r={3.6} fill="#FDE047" opacity="0.32" />
            <circle cx={0} cy={-4.5} r={1.5} fill="#FEF08A" stroke="#D97706" strokeWidth="0.5" />
          </g>
        )}
      </g>

      {/* Front-half seats (in front of tablecloth rim) */}
      {frontSlots.map(renderSlot)}

      {/* Clean Illustrated Temperature & Occupancy Pill */}
      <g transform={`translate(0, ${ry + 21})`}>
        <rect
          x={-48}
          y={-8}
          width={96}
          height={15}
          rx={7.5}
          fill={hasAnyViolation ? "#B91C1C" : isSelected ? "#4A1221" : "#FFFDF7"}
          stroke={hasAnyViolation ? "#FCA5A5" : envPalette.trimStroke}
          strokeWidth="1.15"
          opacity="0.97"
        />
        <circle
          cx={-39}
          cy={-0.5}
          r={3.2}
          fill={hasAnyViolation ? "#FCA5A5" : envPalette.dotColor}
        />
        <text
          x={-23}
          y={2.8}
          textAnchor="middle"
          fontSize="8.2"
          fontWeight="700"
          fill={hasAnyViolation || isSelected ? "#FFFFFF" : "#2D1E17"}
        >
          T{table.table_number}
        </text>
        <text
          x={5}
          y={2.8}
          textAnchor="middle"
          fontSize="8.0"
          fontWeight="700"
          fill={hasAnyViolation || isSelected ? "#FDE68A" : envPalette.trimStroke}
        >
          {(table.effective_temp_c ?? 21.5).toFixed(1)}°
        </text>
        <text
          x={32}
          y={2.8}
          textAnchor="middle"
          fontSize="7.8"
          fontWeight="600"
          fill={hasAnyViolation || isSelected ? "#FDE68A" : "#6B5842"}
        >
          {seatsUsed}/{table.capacity}
        </text>
      </g>

      {/* Subtle WC accessibility tag */}
      {table.accessible_seats > 0 && (
        <g transform={`translate(${rx - 4}, ${-ry - dzPx - 7})`}>
          <rect
            x={-13}
            y={-6.5}
            width={26}
            height={12}
            rx={6}
            fill="#0F766E"
            stroke="#FFFDF7"
            strokeWidth="0.9"
          />
          <text x={0} y={2} textAnchor="middle" fontSize="6.6" fontWeight="700" fill="#FFFFFF">
            WC{table.accessible_seats}
          </text>
        </g>
      )}

      {/* Proposal diff tag */}
      {(addedCount > 0 || movedInCount > 0) && (
        <g transform={`translate(${-rx + 4}, ${-ry - dzPx - 7})`}>
          <rect
            x={-13}
            y={-6.5}
            width={26}
            height={12}
            rx={6}
            fill="#9A3412"
            stroke="#FDE68A"
            strokeWidth="0.9"
          />
          <text x={0} y={2} textAnchor="middle" fontSize="6.8" fontWeight="700" fill="#FEF3C7">
            +{addedCount + movedInCount}
          </text>
        </g>
      )}
    </g>
  );
};

export const TableNode = React.memo(TableNodeInner);
