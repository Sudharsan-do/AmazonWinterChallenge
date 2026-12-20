import React, { useEffect, useMemo, useRef, useState } from "react";
import { Compass, Layers, Maximize2, Move, Play, Snowflake, Sparkles, Wind, ZoomIn, ZoomOut } from "lucide-react";
import { type SnowIntensity, WinterSnowfall } from "../common/WinterSnowfall";
import type {
  ClassifiedTable,
  EnvThresholds,
  Guest,
  GuestMoveDiff,
  Opening,
  SeatingPlan,
  ThermalField,
  VenueConfig,
} from "../../types/wedding";
import { guestGroupColor, initials } from "../../utils/formatters";
import { AmbientWorldActors } from "./AmbientWorldActors";
import { ExteriorScene } from "./ExteriorScene";
import {
  createIsoConfig,
  type DioramaViewMode,
  getCanvasDimensions,
  projectPoint,
  projectPoly,
  unprojectPoint,
} from "./isoProjection";
import { CharacterSprite, deriveCharacterStyle } from "./StorybookCharacters";
import { computeTableSeatLayout, TableNode, thermalFloorColor } from "./TableNode";
import {
  checkTablePositionValid,
  getHallExclusionZones,
  type TablePlacementCheck,
} from "../../utils/venueLayout";

interface VenueDioramaProps {
  venue: VenueConfig;
  classifiedTables: ClassifiedTable[];
  thermalField?: ThermalField | null;
  guests: Guest[];
  activePlan: SeatingPlan | null | undefined;
  proposalDiffs?: GuestMoveDiff[];
  selectedTableId: string | null;
  selectedGuestId: string | null;
  searchQuery: string;
  venueEditMode: boolean;
  onToggleTableDrag?: () => void;
  reducedMotion: boolean;
  snowMode?: SnowIntensity;
  onCycleSnowMode?: () => void;
  onSelectTable: (tableId: string | null) => void;
  onSelectGuest: (guestId: string, tableId: string) => void;
  onManualMoveGuest: (guestId: string, targetTableId: string) => void;
  onRepositionTable: (tableId: string, newX: number, newY: number) => void;
}

interface GuestCoord {
  x: number;
  y: number;
  tableId: string;
  tableNumber: number;
}

interface ActiveWalk {
  guest: Guest;
  kind: "arrive" | "move";
  fromX: number;
  fromY: number;
  ctrlX: number;
  ctrlY: number;
  toX: number;
  toY: number;
  toTableNumber: number;
  startMs: number;
  durationMs: number;
}

function easeInOutCubic(t: number): number {
  return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
}

function evalQuadBezier(t: number, p0: number, p1: number, p2: number): number {
  const u = 1 - t;
  return u * u * p0 + 2 * u * t * p1 + t * t * p2;
}

const FULL_ESTATE_SNOW = Array.from({ length: 140 }, (_, idx) => {
  // Deterministic spread across the full 200% overscan exterior (pure GPU CSS keyframes, 1 circle per flake)
  const fx = ((idx * 0.61803398875) % 1) * 2.1 - 0.55;
  const fy = ((idx * 0.38196601125 + 0.04) % 1) * 1.55 - 0.52;
  const layer = idx % 3;
  return {
    fx,
    fy,
    r: layer === 0 ? 2.4 : layer === 1 ? 3.8 : 5.4,
    op: layer === 0 ? 0.45 : layer === 1 ? 0.72 : 0.88,
    sway: `${(layer === 0 ? 26 : layer === 1 ? 48 : 74) * (idx % 2 === 0 ? 1 : -1)}px`,
    drift: `${84 + (idx % 5) * 22}px`,
    dur: `${(layer === 0 ? 17 : layer === 1 ? 13 : 9.5) + (idx % 5) * 1.6}s`,
    delay: `${-((idx * 1.27) % 20).toFixed(2)}s`,
  };
});

const SNOW_LABELS: Record<SnowIntensity, string> = {
  off: "No Snow",
  gentle: "Light",
  flurry: "Flurry",
  blizzard: "Blizzard",
};

function buildThermalFloorDataUrl(
  thermalField: ThermalField | null | undefined,
  thresholds: EnvThresholds
): string | null {
  if (!thermalField || thermalField.grid.length < 2 || thermalField.nx < 2) return null;
  if (typeof document === "undefined") return null;
  const { nx, ny, grid } = thermalField;
  const canvas = document.createElement("canvas");
  canvas.width = nx;
  canvas.height = ny;
  const ctx = canvas.getContext("2d");
  if (!ctx) return null;
  for (let j = 0; j < ny; j++) {
    for (let i = 0; i < nx; i++) {
      ctx.fillStyle = thermalFloorColor(grid[j][i], thresholds);
      ctx.fillRect(i, j, 1, 1);
    }
  }
  return canvas.toDataURL();
}

export const VenueDiorama: React.FC<VenueDioramaProps> = ({
  venue,
  classifiedTables,
  thermalField,
  guests,
  activePlan,
  proposalDiffs,
  selectedTableId,
  selectedGuestId,
  searchQuery,
  venueEditMode,
  onToggleTableDrag,
  reducedMotion,
  snowMode = "gentle",
  onCycleSnowMode,
  onSelectTable,
  onSelectGuest,
  onManualMoveGuest,
  onRepositionTable,
}) => {
  const svgRef = useRef<SVGSVGElement | null>(null);
  const containerRef = useRef<HTMLDivElement | null>(null);
  const cameraLayerRef = useRef<HTMLDivElement | null>(null);
  const zoomTextRef = useRef<HTMLSpanElement | null>(null);
  const [viewMode, setViewMode] = useState<DioramaViewMode>("isometric");
  // Pure GPU-composited pan/zoom over a 200% overscan SVG canvas (0 React re-renders during scroll/drag!)
  const zoomRef = useRef(1.45);
  const panRef = useRef({ x: 0, y: 0 });
  const [isPanning, setIsPanning] = useState(false);
  const panOriginPx = useRef({ x: 0, y: 0 });
  const panStartClient = useRef({ x: 0, y: 0 });
  const didPanDragRef = useRef(false);

  const [hoveredGuestInfo, setHoveredGuestInfo] = useState<{
    guest: Guest;
    tableId: string;
  } | null>(null);
  const [hoveredTableId, setHoveredTableId] = useState<string | null>(null);
  const [draggingGuestId, setDraggingGuestId] = useState<string | null>(null);
  const [dragFromTableId, setDragFromTableId] = useState<string | null>(null);
  const [dropHoverTableId, setDropHoverTableId] = useState<string | null>(null);
  const pendingDragGuestRef = useRef<{
    guestId: string;
    fromTableId: string;
    startX: number;
    startY: number;
  } | null>(null);
  const dragClientPosRef = useRef<{ x: number; y: number }>({ x: 0, y: 0 });
  const dragGhostRef = useRef<HTMLDivElement | null>(null);

  const [draggingTableId, setDraggingTableId] = useState<string | null>(null);
  const [dragTablePos, setDragTablePos] = useState<{ x: number; y: number } | null>(null);
  const [dragTableBlocked, setDragTableBlocked] = useState<TablePlacementCheck | null>(null);
  const lastValidTablePosRef = useRef<{ x: number; y: number } | null>(null);
  const tableOriginPosRef = useRef<{ x: number; y: number } | null>(null);

  const hallExclusionZones = useMemo(() => getHallExclusionZones(venue), [venue]);

  const prevGuestCoordsRef = useRef<Map<string, GuestCoord> | null>(null);
  const prevViewModeRef = useRef<DioramaViewMode>(viewMode);
  const lastWalkBatchRef = useRef<ActiveWalk[]>([]);
  const [activeWalks, setActiveWalks] = useState<ActiveWalk[]>([]);
  const [animNowMs, setAnimNowMs] = useState<number>(0);

  const iso = useMemo(
    () => createIsoConfig(venue.width, venue.height, viewMode),
    [venue.width, venue.height, viewMode]
  );
  const { totalW, totalH } = useMemo(() => getCanvasDimensions(iso), [iso]);

  const thermalFloorUrl = useMemo(
    () => buildThermalFloorDataUrl(thermalField, venue.thresholds),
    [thermalField, venue.thresholds]
  );

  const applyCamera = (nextZoom: number, nextPanX: number, nextPanY: number) => {
    const z = Math.max(0.8, Math.min(2.8, nextZoom));
    const rect = containerRef.current?.getBoundingClientRect();
    const w = rect?.width ?? 1280;
    const h = rect?.height ?? 800;
    const limX = w * Math.max(0.06, z - 0.54);
    const limY = h * Math.max(0.06, z - 0.54);
    const px = Math.max(-limX, Math.min(limX, nextPanX));
    const py = Math.max(-limY, Math.min(limY, nextPanY));
    zoomRef.current = z;
    panRef.current = { x: px, y: py };
    if (cameraLayerRef.current) {
      cameraLayerRef.current.style.transform = `translate3d(${px}px, ${py}px, 0) scale(${z})`;
    }
    if (zoomTextRef.current) {
      zoomTextRef.current.textContent = `${Math.round(z * 100)}%`;
    }
  };

  const W = venue.width;
  const H = venue.height;

  const guestById = useMemo(() => {
    const m = new Map<string, Guest>();
    for (const g of guests) m.set(g.guest_id, g);
    return m;
  }, [guests]);

  const guestsByTable = useMemo(() => {
    const m = new Map<string, Guest[]>();
    for (const t of classifiedTables) m.set(t.table_id, []);
    if (activePlan) {
      for (const [gid, tid] of Object.entries(activePlan.assignments)) {
        const g = guestById.get(gid);
        if (g && m.has(tid)) m.get(tid)!.push(g);
      }
      for (const arr of m.values()) {
        arr.sort((a, b) => a.guest_id.localeCompare(b.guest_id));
      }
    }
    return m;
  }, [activePlan, classifiedTables, guestById]);

  const currentGuestCoords = useMemo(() => {
    const coords = new Map<string, GuestCoord>();
    for (const t of classifiedTables) {
      const tableGuests = guestsByTable.get(t.table_id) ?? [];
      const { slots } = computeTableSeatLayout(t, tableGuests, iso, venue.table_radius);
      for (const slot of slots) {
        if (slot.guest) {
          coords.set(slot.guest.guest_id, {
            x: slot.screenX,
            y: slot.screenY,
            tableId: t.table_id,
            tableNumber: t.table_number,
          });
        }
      }
    }
    return coords;
  }, [classifiedTables, guestsByTable, iso, venue.table_radius]);

  // Animate guest walking transitions (but reset silently when toggling Cutaway <-> Top-Down)
  useEffect(() => {
    const modeChanged = prevViewModeRef.current !== viewMode;
    prevViewModeRef.current = viewMode;
    const prevMap = prevGuestCoordsRef.current;
    prevGuestCoordsRef.current = currentGuestCoords;

    if (!prevMap || modeChanged || reducedMotion) {
      setActiveWalks([]);
      return;
    }

    const southEnt =
      venue.openings.find((o) => o.kind === "entrance" && o.wall === "south") ??
      venue.openings.find((o) => o.kind === "entrance");
    const entCenter =
      southEnt && southEnt.wall === "south"
        ? southEnt.offset + southEnt.length / 2
        : W / 2;
    const entranceScreen = projectPoint(iso, entCenter, H + 0.3, 0.15);

    const now = performance.now();
    const walks: ActiveWalk[] = [];
    let arriveIdx = 0;

    for (const [gid, dest] of currentGuestCoords.entries()) {
      const prev = prevMap.get(gid);
      const guest = guestById.get(gid);
      if (!guest) continue;

      if (!prev) {
        const ctrl = projectPoint(
          iso,
          entCenter + ((arriveIdx % 3) - 1) * 1.2,
          H * 0.65,
          0.15
        );
        walks.push({
          guest,
          kind: "arrive",
          fromX: entranceScreen.x + ((arriveIdx % 5) - 2) * 8,
          fromY: entranceScreen.y,
          ctrlX: ctrl.x,
          ctrlY: ctrl.y,
          toX: dest.x,
          toY: dest.y,
          toTableNumber: dest.tableNumber,
          startMs: now + Math.min(arriveIdx * 95, 1100),
          durationMs: 1450,
        });
        arriveIdx += 1;
      } else if (prev.tableId !== dest.tableId) {
        const mx = (prev.x + dest.x) / 2;
        const my = (prev.y + dest.y) / 2;
        const dx = dest.x - prev.x;
        const dy = dest.y - prev.y;
        const norm = Math.max(1, Math.hypot(dx, dy));
        const bow = Math.min(44, norm * 0.2);
        walks.push({
          guest,
          kind: "move",
          fromX: prev.x,
          fromY: prev.y,
          ctrlX: mx + (-dy / norm) * bow,
          ctrlY: my + (dx / norm) * bow,
          toX: dest.x,
          toY: dest.y,
          toTableNumber: dest.tableNumber,
          startMs: now,
          durationMs: 1250,
        });
      }
    }

    if (walks.length > 0) {
      lastWalkBatchRef.current = walks;
      setActiveWalks(walks);
      setAnimNowMs(now);
    }
  }, [currentGuestCoords, guestById, iso, H, W, venue.openings, viewMode, reducedMotion]);

  useEffect(() => {
    if (activeWalks.length === 0) return;
    let rafId = 0;
    const tick = (ts: number) => {
      setAnimNowMs(ts);
      if (activeWalks.some((w) => ts < w.startMs + w.durationMs)) {
        rafId = requestAnimationFrame(tick);
      } else {
        setActiveWalks([]);
      }
    };
    rafId = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(rafId);
  }, [activeWalks]);

  const replayLastMovements = () => {
    if (lastWalkBatchRef.current.length === 0 || reducedMotion) return;
    const now = performance.now();
    const minOld = Math.min(...lastWalkBatchRef.current.map((w) => w.startMs));
    setActiveWalks(
      lastWalkBatchRef.current.map((w) => ({ ...w, startMs: now + (w.startMs - minOld) }))
    );
    setAnimNowMs(now);
  };

  const animatingGuestIds = useMemo(
    () => new Set(activeWalks.map((w) => w.guest.guest_id)),
    [activeWalks]
  );

  const diffsByTable = useMemo(() => {
    const m = new Map<string, GuestMoveDiff[]>();
    if (!proposalDiffs) return m;
    for (const d of proposalDiffs) {
      if (d.to_table_id && (d.change_type === "added" || d.change_type === "moved")) {
        const list = m.get(d.to_table_id) ?? [];
        list.push(d);
        m.set(d.to_table_id, list);
      }
    }
    return m;
  }, [proposalDiffs]);

  const matchingGuestIds = useMemo(() => {
    const q = searchQuery.trim().toLowerCase();
    if (!q) return new Set<string>();
    return new Set(
      guests
        .filter(
          (g) =>
            g.name.toLowerCase().includes(q) ||
            g.guest_id.toLowerCase().includes(q) ||
            (g.group && g.group.toLowerCase().includes(q))
        )
        .map((g) => g.guest_id)
    );
  }, [guests, searchQuery]);

  const searchHighlightTableIds = useMemo(() => {
    const s = new Set<string>();
    if (!activePlan || matchingGuestIds.size === 0) return s;
    for (const gid of matchingGuestIds) {
      const tid = activePlan.assignments[gid];
      if (tid) s.add(tid);
    }
    return s;
  }, [activePlan, matchingGuestIds]);

  const focusGuest = useMemo(() => {
    if (hoveredGuestInfo) return hoveredGuestInfo.guest;
    if (selectedGuestId) return guestById.get(selectedGuestId) ?? null;
    return null;
  }, [hoveredGuestInfo, selectedGuestId, guestById]);

  const hoveredTableInfo = useMemo(() => {
    if (!hoveredTableId) return null;
    const t = classifiedTables.find((ct) => ct.table_id === hoveredTableId);
    if (!t) return null;
    const gList = guestsByTable.get(hoveredTableId) ?? [];
    const seatsUsed = gList.reduce((acc, g) => acc + (g.wheelchair_required ? 2 : 1), 0);
    return { table: t, guests: gList, seatsUsed };
  }, [hoveredTableId, classifiedTables, guestsByTable]);

  const relationshipArcs = useMemo(() => {
    if (!focusGuest) return [];
    const origin = currentGuestCoords.get(focusGuest.guest_id);
    if (!origin) return [];
    const arcs: Array<{ key: string; kind: "separated" | "family"; d: string }> = [];

    const addArc = (targetId: string, kind: "separated" | "family") => {
      const dest = currentGuestCoords.get(targetId);
      if (!dest || dest.tableId === origin.tableId) return;
      const mx = (origin.x + dest.x) / 2;
      const my = (origin.y + dest.y) / 2 - 26;
      arcs.push({
        key: `${kind}-${targetId}`,
        kind,
        d: `M ${origin.x} ${origin.y} Q ${mx} ${my} ${dest.x} ${dest.y}`,
      });
    };

    for (const sid of focusGuest.must_not_sit_with) addArc(sid, "separated");
    if (focusGuest.group) {
      for (const other of guests) {
        if (other.guest_id !== focusGuest.guest_id && other.group === focusGuest.group) {
          addArc(other.guest_id, "family");
        }
      }
    }
    return arcs;
  }, [focusGuest, currentGuestCoords, guests]);

  // Painter's sort back-to-front so nearer tables layer cleanly over back tables
  const depthSortedTables = useMemo(() => {
    return [...classifiedTables].sort((a, b) => a.x + a.y - (b.x + b.y));
  }, [classifiedTables]);

  const clientToGrid = (clientX: number, clientY: number): { x: number; y: number } => {
    const svg = svgRef.current;
    if (!svg) return { x: 0, y: 0 };
    const pt = svg.createSVGPoint();
    pt.x = clientX;
    pt.y = clientY;
    const ctm = svg.getScreenCTM();
    if (!ctm) return { x: 0, y: 0 };
    const transformed = pt.matrixTransform(ctm.inverse());
    const { gx, gy } = unprojectPoint(iso, transformed.x, transformed.y);
    return {
      x: Math.max(venue.table_radius + 0.4, Math.min(W - venue.table_radius - 0.4, gx)),
      y: Math.max(venue.table_radius + 0.4, Math.min(H - venue.table_radius - 0.4, gy)),
    };
  };

  const updateDragGhostPos = (clientX: number, clientY: number) => {
    dragClientPosRef.current = { x: clientX, y: clientY };
    if (dragGhostRef.current) {
      dragGhostRef.current.style.transform = `translate3d(${clientX + 14}px, ${clientY - 26}px, 0)`;
    }
  };

  const handleSvgMouseDown = (e: React.MouseEvent<SVGSVGElement>) => {
    if (draggingGuestId || pendingDragGuestRef.current || draggingTableId) return;
    setIsPanning(true);
    didPanDragRef.current = false;
    panStartClient.current = { x: e.clientX, y: e.clientY };
    panOriginPx.current = {
      x: e.clientX - panRef.current.x,
      y: e.clientY - panRef.current.y,
    };
  };

  const handleSvgMouseMove = (e: React.MouseEvent<SVGSVGElement>) => {
    if (pendingDragGuestRef.current && !draggingGuestId) {
      const pending = pendingDragGuestRef.current;
      if (Math.hypot(e.clientX - pending.startX, e.clientY - pending.startY) >= 4) {
        pendingDragGuestRef.current = null;
        dragClientPosRef.current = { x: e.clientX, y: e.clientY };
        setDraggingGuestId(pending.guestId);
        setDragFromTableId(pending.fromTableId);
        setHoveredGuestInfo(null);
      }
      return;
    }
    if (draggingGuestId) {
      updateDragGhostPos(e.clientX, e.clientY);
      return;
    }
    if (draggingTableId) {
      const g = clientToGrid(e.clientX, e.clientY);
      const gx = Number(g.x.toFixed(2));
      const gy = Number(g.y.toFixed(2));
      const direct = checkTablePositionValid(venue, draggingTableId, gx, gy);
      if (direct.valid) {
        lastValidTablePosRef.current = { x: gx, y: gy };
        setDragTablePos({ x: gx, y: gy });
        setDragTableBlocked(null);
      } else {
        const prev = lastValidTablePosRef.current;
        if (prev) {
          // Slide cleanly along the keep-out boundary along X or Y without entering the obstacle
          const slideX = checkTablePositionValid(venue, draggingTableId, gx, prev.y);
          const slideY = checkTablePositionValid(venue, draggingTableId, prev.x, gy);
          if (slideX.valid) {
            const nextPos = { x: gx, y: prev.y };
            lastValidTablePosRef.current = nextPos;
            setDragTablePos(nextPos);
          } else if (slideY.valid) {
            const nextPos = { x: prev.x, y: gy };
            lastValidTablePosRef.current = nextPos;
            setDragTablePos(nextPos);
          }
        }
        setDragTableBlocked(direct);
      }
      return;
    }
    if (isPanning) {
      const dxPx = e.clientX - panStartClient.current.x;
      const dyPx = e.clientY - panStartClient.current.y;
      if (Math.hypot(dxPx, dyPx) > 5) didPanDragRef.current = true;
      applyCamera(
        zoomRef.current,
        e.clientX - panOriginPx.current.x,
        e.clientY - panOriginPx.current.y
      );
    }
  };

  const handleSvgMouseUp = () => {
    pendingDragGuestRef.current = null;
    if (draggingTableId) {
      const commit = lastValidTablePosRef.current ?? dragTablePos;
      const orig = tableOriginPosRef.current;
      if (
        commit &&
        checkTablePositionValid(venue, draggingTableId, commit.x, commit.y).valid &&
        (!orig || orig.x !== commit.x || orig.y !== commit.y)
      ) {
        onRepositionTable(draggingTableId, commit.x, commit.y);
      }
      setDraggingTableId(null);
      setDragTablePos(null);
      setDragTableBlocked(null);
      lastValidTablePosRef.current = null;
      tableOriginPosRef.current = null;
    }
    if (draggingGuestId) {
      if (dropHoverTableId && dropHoverTableId !== dragFromTableId) {
        onManualMoveGuest(draggingGuestId, dropHoverTableId);
      }
      setDraggingGuestId(null);
      setDragFromTableId(null);
      setDropHoverTableId(null);
    }
    setIsPanning(false);
  };

  // Global mouseup safety cleanup if user releases drag outside the canvas
  useEffect(() => {
    const handleWindowMouseUp = () => {
      pendingDragGuestRef.current = null;
      setDraggingGuestId(null);
      setDragFromTableId(null);
      setDropHoverTableId(null);
      setDraggingTableId(null);
      setDragTablePos(null);
      setDragTableBlocked(null);
      lastValidTablePosRef.current = null;
      tableOriginPosRef.current = null;
      setIsPanning(false);
    };
    window.addEventListener("mouseup", handleWindowMouseUp);
    return () => window.removeEventListener("mouseup", handleWindowMouseUp);
  }, []);

  const zoomToPoint = (nextZoom: number, clientX?: number, clientY?: number) => {
    const z = Math.max(0.8, Math.min(2.8, nextZoom));
    const rect = containerRef.current?.getBoundingClientRect();
    if (rect && clientX !== undefined && clientY !== undefined) {
      const oldZ = zoomRef.current;
      const cx = rect.left + rect.width / 2;
      const cy = rect.top + rect.height / 2;
      const relX = clientX - cx;
      const relY = clientY - cy;
      const uX = (relX - panRef.current.x) / oldZ;
      const uY = (relY - panRef.current.y) / oldZ;
      applyCamera(z, relX - uX * z, relY - uY * z);
    } else {
      applyCamera(z, panRef.current.x, panRef.current.y);
    }
  };

  // Non-passive native wheel & gesture listeners so browser page zoom NEVER hijacks canvas zoom/pinch!
  useEffect(() => {
    const el = containerRef.current;
    if (!el) return;

    const onNativeWheel = (e: WheelEvent) => {
      e.preventDefault();
      e.stopPropagation();

      if (!e.ctrlKey && !e.metaKey && Math.abs(e.deltaX) > 1) {
        applyCamera(
          zoomRef.current,
          panRef.current.x - e.deltaX,
          panRef.current.y - e.deltaY
        );
        return;
      }

      const sensitivity = e.ctrlKey ? 0.011 : 0.0026;
      const factor = Math.exp(-e.deltaY * sensitivity);
      zoomToPoint(zoomRef.current * factor, e.clientX, e.clientY);
    };

    const preventGesture = (e: Event) => {
      e.preventDefault();
    };

    el.addEventListener("wheel", onNativeWheel, { passive: false });
    el.addEventListener("gesturestart", preventGesture, { passive: false });
    el.addEventListener("gesturechange", preventGesture, { passive: false });
    el.addEventListener("gestureend", preventGesture, { passive: false });
    return () => {
      el.removeEventListener("wheel", onNativeWheel);
      el.removeEventListener("gesturestart", preventGesture);
      el.removeEventListener("gesturechange", preventGesture);
      el.removeEventListener("gestureend", preventGesture);
    };
  }, []);

  const isIso = viewMode === "isometric";
  const backWallH = isIso ? 3.4 : 0;
  const frontWallH = isIso ? 0.65 : 0;
  const wallT = 0.48;

  // Render tall arched winter windows + curtains on back walls (North & West)
  const renderBackWallOpening = (op: Opening) => {
    if (op.wall !== "north" && op.wall !== "west") return null;
    const isWindow = op.kind === "window";
    const s0 = op.offset;
    const s1 = op.offset + op.length;
    const zBot = isWindow ? 0.65 : 0;
    const zTop = 2.85;

    if (!isIso) {
      const p0 = op.wall === "north" ? projectPoint(iso, s0, 0) : projectPoint(iso, 0, s0);
      const p1 = op.wall === "north" ? projectPoint(iso, s1, 0) : projectPoint(iso, 0, s1);
      return (
        <g key={op.opening_id}>
          <line
            x1={p0.x}
            y1={p0.y}
            x2={p1.x}
            y2={p1.y}
            stroke={isWindow ? "#38BDF8" : "#D97706"}
            strokeWidth="7"
            strokeLinecap="round"
          />
        </g>
      );
    }

    const pt = (s: number, z: number): [number, number, number] =>
      op.wall === "north" ? [s, 0.02, z] : [0.02, s, z];

    const midS = (s0 + s1) / 2;
    const mid1 = s0 + (s1 - s0) * 0.33;
    const mid2 = s0 + (s1 - s0) * 0.67;

    // Drape width at outer sides of window
    const curtainW = Math.min(0.55, op.length * 0.16);

    return (
      <g key={op.opening_id}>
        {/* Window / Door Glass Frame */}
        <polygon
          points={projectPoly(iso, [pt(s0, zBot), pt(s1, zBot), pt(s1, zTop), pt(s0, zTop)])}
          fill={isWindow ? "#D6E8F5" : "#8A6240"}
          stroke="#3E2D20"
          strokeWidth="1.2"
        />
        {/* Crisp Window Mullions */}
        {isWindow && (
          <>
            {[mid1, mid2].map((ms, i) => {
              const a = projectPoint(iso, ...pt(ms, zBot));
              const b = projectPoint(iso, ...pt(ms, zTop));
              return <line key={i} x1={a.x} y1={a.y} x2={b.x} y2={b.y} stroke="#4A3728" strokeWidth="0.9" />;
            })}
            {[1.4, 2.15].map((mz, i) => {
              const a = projectPoint(iso, ...pt(s0, mz));
              const b = projectPoint(iso, ...pt(s1, mz));
              return <line key={i} x1={a.x} y1={a.y} x2={b.x} y2={b.y} stroke="#4A3728" strokeWidth="0.9" />;
            })}
            {/* Crisp frosty diagonal sheen across winter window panes */}
            <polygon
              points={projectPoly(iso, [
                pt(s0 + curtainW * 0.72, zTop - 0.12),
                pt(s0 + curtainW * 0.72 + op.length * 0.22, zTop - 0.12),
                pt(s0 + curtainW * 0.72 + op.length * 0.06, zBot + 0.15),
                pt(s0 + curtainW * 0.72, zBot + 0.15),
              ])}
              fill="#FFFFFF"
              opacity="0.34"
            />
            {/* Flowing Golden Silk Drapes on Left & Right of Window */}
            <polygon
              points={projectPoly(iso, [
                pt(s0, zBot),
                pt(s0 + curtainW, zBot),
                pt(s0 + curtainW * 0.7, zTop),
                pt(s0, zTop),
              ])}
              fill="#DDA853"
              stroke="#6B4423"
              strokeWidth="0.9"
            />
            <polygon
              points={projectPoly(iso, [
                pt(s1 - curtainW, zBot),
                pt(s1, zBot),
                pt(s1, zTop),
                pt(s1 - curtainW * 0.7, zTop),
              ])}
              fill="#DDA853"
              stroke="#6B4423"
              strokeWidth="0.9"
            />
          </>
        )}
        {/* Animated Cool Airflow Streaks entering hall */}
        {[0.3, 0.55, 0.78].map((frac, i) => {
          const s = s0 + op.length * frac;
          const start = op.wall === "north" ? projectPoint(iso, s, 0.3, 0.5) : projectPoint(iso, 0.3, s, 0.5);
          const ctrl = op.wall === "north" ? projectPoint(iso, s + 0.4, 1.4, 0.25) : projectPoint(iso, 1.4, s + 0.4, 0.25);
          const end = op.wall === "north" ? projectPoint(iso, s - 0.3, 2.4, 0.1) : projectPoint(iso, 2.4, s - 0.3, 0.1);
          return (
            <path
              key={i}
              d={`M ${start.x} ${start.y} Q ${ctrl.x} ${ctrl.y} ${end.x} ${end.y}`}
              fill="none"
              stroke="#0284C7"
              strokeWidth="1.6"
              strokeLinecap="round"
              className="anim-airflow"
              opacity="0.52"
            />
          );
        })}
        {/* Subtle window label */}
        {(() => {
          const lp = projectPoint(iso, ...pt(midS, zTop + 0.25));
          return (
            <text
              x={lp.x}
              y={lp.y}
              textAnchor="middle"
              fontSize="8"
              fontWeight="600"
              fill="#5C4A38"
              opacity="0.85"
            >
              {op.label}
            </text>
          );
        })()}
      </g>
    );
  };

  // Render low cutaway front walls (South & East) with open entrance & low window markers
  const renderFrontCutawayWall = (wall: "south" | "east") => {
    const openings = venue.openings
      .filter((o) => o.wall === wall)
      .sort((a, b) => a.offset - b.offset);

    if (!isIso) {
      return openings.map((op) => {
        const p0 = wall === "south" ? projectPoint(iso, op.offset, H) : projectPoint(iso, W, op.offset);
        const p1 =
          wall === "south"
            ? projectPoint(iso, op.offset + op.length, H)
            : projectPoint(iso, W, op.offset + op.length);
        return (
          <line
            key={op.opening_id}
            x1={p0.x}
            y1={p0.y}
            x2={p1.x}
            y2={p1.y}
            stroke={op.kind === "window" ? "#38BDF8" : "#D97706"}
            strokeWidth="7"
            strokeLinecap="round"
          />
        );
      });
    }

    const totalLen = wall === "south" ? W : H;
    const segments: Array<{ s0: number; s1: number; op?: Opening }> = [];
    let cursor = 0;
    for (const op of openings) {
      const a = Math.max(0, Math.min(totalLen, op.offset));
      const b = Math.max(a, Math.min(totalLen, op.offset + op.length));
      if (a > cursor) segments.push({ s0: cursor, s1: a });
      segments.push({ s0: a, s1: b, op });
      cursor = b;
    }
    if (cursor < totalLen) segments.push({ s0: cursor, s1: totalLen });

    return (
      <g>
        {segments.map((seg, idx) => {
          const { s0, s1, op } = seg;
          const isEntrance = op?.kind === "entrance";
          const isWindow = op?.kind === "window";

          if (isEntrance && op) {
            // Open archway + double wooden doors angled out + gable frame overhead!
            const mid = (s0 + s1) / 2;
            const labelPt =
              wall === "south" ? projectPoint(iso, mid, H + 0.6, 0) : projectPoint(iso, W + 0.6, mid, 0);
            const postA =
              wall === "south" ? projectPoint(iso, s0, H, 0) : projectPoint(iso, W, s0, 0);
            const postATop =
              wall === "south" ? projectPoint(iso, s0, H, 2.3) : projectPoint(iso, W, s0, 2.3);
            const postB =
              wall === "south" ? projectPoint(iso, s1, H, 0) : projectPoint(iso, W, s1, 0);
            const postBTop =
              wall === "south" ? projectPoint(iso, s1, H, 2.3) : projectPoint(iso, W, s1, 2.3);
            const gablePeak =
              wall === "south" ? projectPoint(iso, mid, H, 3.35) : projectPoint(iso, W, mid, 3.35);

            return (
              <g key={`ent-${idx}`}>
                {/* Threshold brass runner */}
                <polygon
                  points={
                    wall === "south"
                      ? projectPoly(iso, [
                          [s0, H - 0.1, 0],
                          [s1, H - 0.1, 0],
                          [s1, H + wallT, 0],
                          [s0, H + wallT, 0],
                        ])
                      : projectPoly(iso, [
                          [W - 0.1, s0, 0],
                          [W + wallT, s0, 0],
                          [W + wallT, s1, 0],
                          [W - 0.1, s1, 0],
                        ])
                  }
                  fill="#D6B57C"
                  stroke="#5C4430"
                  strokeWidth="1"
                />
                {/* Timber entrance portico pillars & open truss gable (see-through!) */}
                <line x1={postA.x} y1={postA.y} x2={postATop.x} y2={postATop.y} stroke="#4A3728" strokeWidth="2.5" />
                <line x1={postB.x} y1={postB.y} x2={postBTop.x} y2={postBTop.y} stroke="#4A3728" strokeWidth="2.5" />
                <polygon
                  points={`${postATop.x},${postATop.y} ${gablePeak.x},${gablePeak.y} ${postBTop.x},${postBTop.y}`}
                  fill="#D4B483"
                  fillOpacity="0.22"
                  stroke="#5C4430"
                  strokeWidth="1.6"
                />
                {/* Fresh snow dusting along entrance portico gable roof */}
                <polyline
                  points={`${postATop.x},${postATop.y - 1} ${gablePeak.x},${gablePeak.y - 1.5} ${postBTop.x},${postBTop.y - 1}`}
                  fill="none"
                  stroke="#F0F8FF"
                  strokeWidth="3.2"
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  opacity="0.92"
                />
                {/* Airflow streaks entering doorway */}
                {[0.3, 0.5, 0.7].map((f, i) => {
                  const s = s0 + (s1 - s0) * f;
                  const p0 =
                    wall === "south"
                      ? projectPoint(iso, s, H + 0.1, 0.25)
                      : projectPoint(iso, W + 0.1, s, 0.25);
                  const pc =
                    wall === "south"
                      ? projectPoint(iso, s + 0.3, H - 1.1, 0.2)
                      : projectPoint(iso, W - 1.1, s + 0.3, 0.2);
                  const p1 =
                    wall === "south"
                      ? projectPoint(iso, s - 0.2, H - 2.1, 0.1)
                      : projectPoint(iso, W - 2.1, s - 0.2, 0.1);
                  return (
                    <path
                      key={i}
                      d={`M ${p0.x} ${p0.y} Q ${pc.x} ${pc.y} ${p1.x} ${p1.y}`}
                      fill="none"
                      stroke="#0284C7"
                      strokeWidth="1.5"
                      strokeLinecap="round"
                      className="anim-airflow"
                      opacity="0.5"
                    />
                  );
                })}
                <rect
                  x={labelPt.x - 42}
                  y={labelPt.y + 4.5}
                  width={84}
                  height={13}
                  rx={6.5}
                  fill="#0F172A"
                  fillOpacity="0.68"
                  stroke="#E2E8F0"
                  strokeWidth="0.6"
                  strokeOpacity="0.55"
                />
                <text
                  x={labelPt.x}
                  y={labelPt.y + 13.8}
                  textAnchor="middle"
                  fontSize="8.0"
                  fontWeight="700"
                  fill="#F8FAFC"
                  letterSpacing="0.03em"
                >
                  {op.label}
                </text>
              </g>
            );
          }

          // Solid low cutaway plinth OR frosted window plinth
          const h = isWindow ? 0.55 : frontWallH;
          const colorFront = isWindow ? "#CBE3F5" : "#E5D8BF";
          const colorTop = isWindow ? "#E3F1FA" : "#F1E7D4";

          const outerFace =
            wall === "south"
              ? projectPoly(iso, [
                  [s0, H + wallT, 0],
                  [s1, H + wallT, 0],
                  [s1, H + wallT, h],
                  [s0, H + wallT, h],
                ])
              : projectPoly(iso, [
                  [W + wallT, s0, 0],
                  [W + wallT, s1, 0],
                  [W + wallT, s1, h],
                  [W + wallT, s0, h],
                ]);
          const topCap =
            wall === "south"
              ? projectPoly(iso, [
                  [s0, H, h],
                  [s1, H, h],
                  [s1, H + wallT, h],
                  [s0, H + wallT, h],
                ])
              : projectPoly(iso, [
                  [W, s0, h],
                  [W + wallT, s0, h],
                  [W + wallT, s1, h],
                  [W, s1, h],
                ]);

          return (
            <g key={`seg-${wall}-${idx}`}>
              <polygon points={outerFace} fill={colorFront} stroke="#4A3728" strokeWidth="1.2" />
              <polygon points={topCap} fill={colorTop} stroke="#4A3728" strokeWidth="1.1" />
              {isWindow &&
                [0.35, 0.68].map((f, i) => {
                  const s = s0 + (s1 - s0) * f;
                  const p0 =
                    wall === "south"
                      ? projectPoint(iso, s, H, 0.3)
                      : projectPoint(iso, W, s, 0.3);
                  const pc =
                    wall === "south"
                      ? projectPoint(iso, s + 0.3, H - 1.1, 0.2)
                      : projectPoint(iso, W - 1.1, s + 0.3, 0.2);
                  const p1 =
                    wall === "south"
                      ? projectPoint(iso, s - 0.2, H - 2.0, 0.1)
                      : projectPoint(iso, W - 2.0, s - 0.2, 0.1);
                  return (
                    <path
                      key={i}
                      d={`M ${p0.x} ${p0.y} Q ${pc.x} ${pc.y} ${p1.x} ${p1.y}`}
                      fill="none"
                      stroke="#0284C7"
                      strokeWidth="1.5"
                      strokeLinecap="round"
                      className="anim-airflow"
                      opacity="0.5"
                    />
                  );
                })}
            </g>
          );
        })}
      </g>
    );
  };

  const draggingGuest = draggingGuestId ? guestById.get(draggingGuestId) : null;
  const dropHoverTable = dropHoverTableId
    ? classifiedTables.find((t) => t.table_id === dropHoverTableId) ?? null
    : null;
  const dragTetherPoints = useMemo(() => {
    if (!draggingGuest || !dragFromTableId || !dropHoverTableId || dragFromTableId === dropHoverTableId) {
      return null;
    }
    const tFrom = classifiedTables.find((t) => t.table_id === dragFromTableId);
    const tTo = classifiedTables.find((t) => t.table_id === dropHoverTableId);
    if (!tFrom || !tTo) return null;
    const p1 = projectPoint(iso, tFrom.x, tFrom.y, 0.2);
    const p2 = projectPoint(iso, tTo.x, tTo.y, 0.2);
    const mx = (p1.x + p2.x) / 2;
    const my = Math.min(p1.y, p2.y) - 36;
    return { p1, p2, d: `M ${p1.x} ${p1.y} Q ${mx} ${my} ${p2.x} ${p2.y}` };
  }, [draggingGuest, dragFromTableId, dropHoverTableId, classifiedTables, iso]);

  return (
    <div
      ref={containerRef}
      className={`relative w-full h-full overflow-hidden bg-[#091322] select-none ${
        reducedMotion ? "reduced-motion" : ""
      }`}
      style={{ touchAction: "none" }}
    >
      {/* GPU-composited perimeter snowfall (masks out the banquet hall center so tables & names stay crystal clear!) */}
      <WinterSnowfall
        mode={snowMode}
        reducedMotion={reducedMotion}
        clearCenter
        className="pointer-events-none absolute inset-0 z-[5] overflow-hidden"
      />

      {/* Minimal Thermal Gradient & Accessibility Legend Pill (Bottom-Left) */}
      <div className="frost-pill absolute bottom-3 left-3 z-10 flex items-center gap-3 rounded-full px-3 py-1 text-[11px] text-[#3B1822]">
        <span className="inline-flex items-center gap-1 font-semibold tabular-nums text-sky-700">
          <Snowflake className="w-3 h-3 text-sky-500" />
          {(thermalField?.min_temp_c ?? 14).toFixed(0)}°C
        </span>
        <span
          className="w-16 h-2 rounded-full border border-white/70 shadow-inner"
          style={{
            background: "linear-gradient(90deg, #60A5FA 0%, #94A3B8 48%, #FDE68A 72%, #EA580C 100%)",
          }}
          title="Continuous 2D heat-diffusion gradient across Draught and Warm interior zones"
        />
        <span className="inline-flex items-center gap-1 font-semibold tabular-nums text-amber-800">
          <Wind className="w-3 h-3 text-amber-600" />
          {(thermalField?.max_temp_c ?? 23).toFixed(0)}°C
        </span>
        <span className="inline-flex items-center gap-1.5 font-medium text-teal-800 border-l border-stone-300/80 pl-2.5">
          <span className="w-3 h-1.5 rounded-full bg-teal-600" />
          WC = 2 seats
        </span>
      </div>

      {/* Floating 60fps Drag Ghost Character + Destination Pill */}
      {draggingGuest && (
        <div
          ref={dragGhostRef}
          style={{
            position: "fixed",
            left: 0,
            top: 0,
            transform: `translate3d(${dragClientPosRef.current.x + 14}px, ${
              dragClientPosRef.current.y - 26
            }px, 0)`,
            pointerEvents: "none",
            zIndex: 60,
          }}
          className="flex items-center gap-2 rounded-full border-2 border-amber-300 bg-[#2E0B15]/95 px-3 py-1.5 shadow-2xl backdrop-blur-md"
        >
          <div className="w-8 h-8 rounded-full bg-[#FAF4E8] border border-amber-400/70 flex items-center justify-center overflow-hidden shrink-0 shadow-inner">
            <svg width="32" height="32" viewBox="-16 -24 32 32">
              <CharacterSprite
                styleInfo={deriveCharacterStyle(draggingGuest.guest_id, {
                  overrideColor: guestGroupColor(draggingGuest),
                  isElder: draggingGuest.draught_free_required,
                })}
                scale={1.15}
                facing="right"
                pose="walk"
                walkPhase={0.9}
                wheelchair={draggingGuest.wheelchair_required}
                laughing
                highlight
              />
            </svg>
          </div>
          <div className="leading-tight pr-1">
            <div className="text-xs font-bold text-amber-50 whitespace-nowrap">
              {draggingGuest.name}
            </div>
            <div
              className={`text-[10px] font-semibold whitespace-nowrap ${
                dropHoverTable && dropHoverTable.table_id !== dragFromTableId
                  ? "text-emerald-300"
                  : "text-amber-200/80"
              }`}
            >
              {dropHoverTable && dropHoverTable.table_id !== dragFromTableId
                ? `Drop → Table ${dropHoverTable.table_number}`
                : "Drag onto destination table"}
            </div>
          </div>
        </div>
      )}

      {/* Drag Feedback Banner */}
      {draggingGuest && (
        <div className="absolute top-14 left-1/2 -translate-x-1/2 z-20 rounded-full border border-emerald-400/45 bg-[#2E0B15]/95 px-4 py-1 text-xs font-medium text-amber-100 shadow-xl flex items-center gap-2 pointer-events-none">
          <Move className="w-3.5 h-3.5 text-amber-300" />
          <span>
            Moving <strong>{draggingGuest.name}</strong>
            {dropHoverTable && dropHoverTable.table_id !== dragFromTableId
              ? ` → Table ${dropHoverTable.table_number}`
              : " — drop on any table"}
          </span>
        </div>
      )}

      {/* Active Walking Animation Pill */}
      {activeWalks.length > 0 && !draggingGuest && (
        <div className="absolute top-14 left-1/2 -translate-x-1/2 z-20 rounded-full border border-emerald-600/40 bg-emerald-950/90 px-3.5 py-1 text-xs font-medium text-emerald-100 shadow-xl flex items-center gap-2">
          <span className="w-2 h-2 rounded-full bg-emerald-400 animate-ping" />
          <span>
            {activeWalks.length === 1
              ? `${activeWalks[0].guest.name} → Table ${activeWalks[0].toTableNumber}`
              : `${activeWalks.length} guests walking to seats`}
          </span>
        </div>
      )}

      {/* Venue Table Drag Mode Pill */}
      {venueEditMode && !draggingGuest && activeWalks.length === 0 && (
        <div
          className={`absolute top-14 left-1/2 -translate-x-1/2 z-20 rounded-full px-3.5 py-1 text-xs font-medium shadow-lg flex items-center gap-2.5 border ${
            dragTableBlocked && !dragTableBlocked.valid
              ? "border-red-500/60 bg-red-50/95 text-red-900"
              : "border-sky-700/45 bg-[#FFFDF8]/95 text-sky-900"
          }`}
        >
          <Move
            className={`w-3.5 h-3.5 ${
              dragTableBlocked && !dragTableBlocked.valid ? "text-red-600" : "text-sky-700"
            }`}
          />
          <span>
            {dragTableBlocked && !dragTableBlocked.valid
              ? `Blocked: keep clear of ${dragTableBlocked.reason}`
              : draggingTableId && dragTablePos
              ? `Moving Table (${dragTablePos.x}, ${dragTablePos.y}) — release to snap`
              : "Table Drag & Drop Active — dashed areas show no-overlap zones"}
          </span>
          {onToggleTableDrag && !draggingTableId && (
            <button
              type="button"
              onClick={onToggleTableDrag}
              className="rounded-full bg-sky-700 hover:bg-sky-800 text-white px-2.5 py-0.5 text-[11px] font-semibold transition"
            >
              Done
            </button>
          )}
        </div>
      )}

      {/* Minimal Bottom-Right View Toggle, Replay & Zoom Controls */}
      <div className="absolute bottom-3 right-3 z-10 flex items-center gap-1.5">
        {lastWalkBatchRef.current.length > 0 && !reducedMotion && (
          <button
            type="button"
            onClick={replayLastMovements}
            className="inline-flex items-center gap-1 rounded-full border border-[#C9A96E]/55 bg-[#4A1221] hover:bg-[#61182C] px-3 py-1 text-[11px] font-medium text-amber-100 shadow-md transition"
            title="Replay last guest movement"
          >
            <Play className="w-2.5 h-2.5 text-amber-300 fill-amber-300" />
            Replay
          </button>
        )}

        {onCycleSnowMode && (
          <button
            type="button"
            onClick={onCycleSnowMode}
            className={`inline-flex items-center gap-1 rounded-full px-2.5 py-1 text-[11px] font-semibold transition ${
              snowMode === "blizzard"
                ? "bg-sky-700 text-sky-50 border border-sky-300/70 shadow-md"
                : snowMode === "off"
                ? "frost-pill text-stone-500 hover:text-[#3B1822]"
                : "frost-pill text-sky-900 hover:bg-sky-50"
            }`}
            title="Cycle snowfall intensity (Flurry · Blizzard · Light · Off)"
          >
            <Snowflake
              className={`w-3 h-3 ${
                snowMode === "blizzard" && !reducedMotion
                  ? "text-sky-200 animate-spin"
                  : snowMode === "blizzard"
                  ? "text-sky-200"
                  : snowMode === "off"
                  ? "text-stone-400"
                  : "text-sky-600"
              }`}
              style={snowMode === "blizzard" && !reducedMotion ? { animationDuration: "6s" } : undefined}
            />
            {SNOW_LABELS[snowMode]}
          </button>
        )}

        <button
          type="button"
          onClick={() => applyCamera(1.45, 0, 0)}
          className="frost-pill inline-flex items-center gap-1 rounded-full hover:bg-amber-50/90 px-2.5 py-1 text-[11px] font-semibold text-[#3B1822] transition"
          title="Center on banquet hall (drag canvas to explore)"
        >
          <Sparkles className="w-3 h-3 text-[#B45309]" />
          Hall
        </button>

        <button
          type="button"
          onClick={() => applyCamera(1.0, 0, 0)}
          className="frost-pill inline-flex items-center gap-1 rounded-full hover:bg-amber-50/90 px-2.5 py-1 text-[11px] font-semibold text-[#3B1822] transition"
          title="Full-bleed 40-table estate overview"
        >
          <Maximize2 className="w-3 h-3 text-[#7F1D3A]" />
          Estate
        </button>

        <button
          type="button"
          onClick={() => setViewMode((m) => (m === "isometric" ? "topdown" : "isometric"))}
          className="frost-pill inline-flex items-center gap-1.5 rounded-full hover:bg-amber-50/90 px-3 py-1 text-[11px] font-semibold text-[#3B1822] transition"
          title="Switch between Isometric Cutaway and Flat Top-Down Bird's-Eye View"
        >
          <Layers className="w-3 h-3 text-[#7F1D3A]" />
          {viewMode === "isometric" ? "Cutaway" : "Top-Down"}
        </button>

        <div
          className="frost-pill flex items-center gap-0.5 rounded-full px-1.5 py-0.5"
          title="Drag background to pan · Scroll to zoom"
        >
          <button
            type="button"
            onClick={() => applyCamera(zoomRef.current - 0.15, panRef.current.x, panRef.current.y)}
            className="p-1 rounded-full text-[#3B1822] hover:bg-amber-100/70 transition"
            title="Zoom out"
          >
            <ZoomOut className="w-3.5 h-3.5" />
          </button>
          <span ref={zoomTextRef} className="px-1 text-[11px] font-semibold tabular-nums text-[#3B1822]">
            {Math.round(zoomRef.current * 100)}%
          </span>
          <button
            type="button"
            onClick={() => applyCamera(zoomRef.current + 0.15, panRef.current.x, panRef.current.y)}
            className="p-1 rounded-full text-[#3B1822] hover:bg-amber-100/70 transition"
            title="Zoom in"
          >
            <ZoomIn className="w-3.5 h-3.5" />
          </button>
        </div>
      </div>

      {/* Minimal Left Hover Card: Individual Guest or All People at Hovered Table */}
      {hoveredGuestInfo && !draggingGuest ? (
        <div className="frost-card absolute bottom-11 left-3 z-20 rounded-xl px-3 py-2 text-xs text-[#2D1E17] pointer-events-none max-w-xs">
          <div className="font-bold text-[#4A1221]">{hoveredGuestInfo.guest.name}</div>
          <div className="text-[11px] text-stone-600">
            {hoveredGuestInfo.guest.group || hoveredGuestInfo.guest.guest_id}
            {hoveredGuestInfo.guest.wheelchair_required ? " · WC (2 seats)" : ""}
            {hoveredGuestInfo.guest.draught_free_required ? " · Draught-free" : ""}
          </div>
        </div>
      ) : hoveredTableInfo && !draggingGuest ? (
        <div className="frost-card absolute bottom-11 left-3 z-20 w-64 rounded-xl px-3 py-2.5 text-xs text-[#2D1E17] pointer-events-none">
          <div className="flex items-center justify-between gap-2 pb-1.5 mb-1.5 border-b border-amber-900/15">
            <div className="font-bold text-[#4A1221]">
              Table {hoveredTableInfo.table.table_number}
              <span className="ml-1.5 font-semibold text-[11px] text-stone-500">
                {(hoveredTableInfo.table.effective_temp_c ?? 21.5).toFixed(1)}°C
              </span>
            </div>
            <div className="flex items-center gap-1 text-[10px] font-semibold">
              <span
                className={`rounded-full px-1.5 py-0.5 capitalize ${
                  hoveredTableInfo.table.effective_env === "warm"
                    ? "bg-amber-100 text-amber-900"
                    : "bg-slate-200 text-slate-800"
                }`}
              >
                {hoveredTableInfo.table.effective_env}
              </span>
              <span className="rounded-full bg-stone-100 px-1.5 py-0.5 text-stone-700 tabular-nums">
                {hoveredTableInfo.seatsUsed}/{hoveredTableInfo.table.capacity}
              </span>
            </div>
          </div>

          {hoveredTableInfo.guests.length === 0 ? (
            <div className="text-[11px] text-stone-400 italic py-0.5">No guests seated yet</div>
          ) : (
            <ul className="space-y-1 max-h-56 overflow-y-auto pr-0.5">
              {hoveredTableInfo.guests.map((g) => (
                <li key={g.guest_id} className="flex items-center justify-between gap-2 text-[11px]">
                  <div className="flex items-center gap-1.5 min-w-0">
                    <span
                      className="w-2 h-2 rounded-full shrink-0"
                      style={{ backgroundColor: guestGroupColor(g) }}
                    />
                    <span className="font-medium text-stone-900 truncate">{g.name}</span>
                  </div>
                  <div className="flex items-center gap-1 shrink-0 text-[10px] text-stone-500">
                    {g.group && <span className="truncate max-w-[76px]">{g.group}</span>}
                    {g.wheelchair_required && (
                      <span className="rounded bg-teal-100 text-teal-900 px-1 font-semibold">WC</span>
                    )}
                    {g.draught_free_required && (
                      <span className="rounded bg-sky-100 text-sky-900 px-1 font-semibold">DF</span>
                    )}
                  </div>
                </li>
              ))}
            </ul>
          )}
        </div>
      ) : null}

      {/* GPU-Composited 200% Overscan Diorama Camera (120fps pan & zoom, zero dead outer edge!) */}
      <div
        ref={cameraLayerRef}
        style={{
          position: "absolute",
          left: "-50%",
          top: "-50%",
          width: "200%",
          height: "200%",
          transformOrigin: "center center",
          willChange: "transform",
          transform: `translate3d(${panRef.current.x}px, ${panRef.current.y}px, 0) scale(${zoomRef.current})`,
        }}
      >
        <svg
          ref={svgRef}
          viewBox={`${(-totalW * 0.5).toFixed(1)} ${(-totalH * 0.5).toFixed(1)} ${(totalW * 2).toFixed(1)} ${(totalH * 2).toFixed(1)}`}
          preserveAspectRatio="xMidYMid slice"
          className={`w-full h-full block ${isPanning ? "cursor-grabbing" : "cursor-grab"}`}
          onMouseDown={handleSvgMouseDown}
          onMouseMove={handleSvgMouseMove}
          onMouseUp={handleSvgMouseUp}
          onMouseLeave={handleSvgMouseUp}
          onClick={() => {
            if (!draggingGuestId && !draggingTableId && !didPanDragRef.current) {
              onSelectTable(null);
            }
          }}
        >
          {/* Illustrated Winter Garden Exterior & Expansive Dark Snowy Grounds */}
          <ExteriorScene venue={venue} iso={iso} reducedMotion={reducedMotion} />

          {/* Lightweight GPU-composited Snow across 200% Winter Sky & Snowy Grounds (underneath indoor hall floor) */}
          {!reducedMotion && snowMode !== "off" && (
            <g className="pointer-events-none select-none">
              {FULL_ESTATE_SNOW.map((sf, idx) => (
                <circle
                  key={idx}
                  cx={sf.fx * totalW}
                  cy={sf.fy * totalH}
                  r={snowMode === "blizzard" ? sf.r * 1.18 : snowMode === "gentle" ? sf.r * 0.85 : sf.r}
                  fill="#F0F8FF"
                  className="anim-snow"
                  style={
                    {
                      "--snow-dur": snowMode === "blizzard" ? `${parseFloat(sf.dur) * 0.62}s` : sf.dur,
                      "--snow-delay": sf.delay,
                      "--snow-op": snowMode === "gentle" ? sf.op * 0.72 : sf.op,
                      "--snow-sway": sf.sway,
                      "--snow-drift": sf.drift,
                    } as React.CSSProperties
                  }
                />
              ))}
            </g>
          )}

          {/* Warm Sandstone & Marble Tiled Hall Floor with Golden Interior Illumination + Cached 2D Thermal Diffusion Image */}
          <defs>
            <radialGradient id="interior-warm-glow" cx="50%" cy="48%" r="60%">
              <stop offset="0%" stopColor="#FEF3C7" stopOpacity="0.98" />
              <stop offset="55%" stopColor="#FCE7BD" stopOpacity="0.96" />
              <stop offset="100%" stopColor="#F5DBA8" stopOpacity="0.95" />
            </radialGradient>
            <radialGradient id="chandelier-floor-pool" cx="50%" cy="50%" r="50%">
              <stop offset="0%" stopColor="#FCD34D" stopOpacity="0.48" />
              <stop offset="50%" stopColor="#F59E0B" stopOpacity="0.16" />
              <stop offset="100%" stopColor="#F59E0B" stopOpacity="0" />
            </radialGradient>
            <clipPath id="hall-floor-clip">
              <polygon
                points={projectPoly(iso, [
                  [0, 0, 0],
                  [W, 0, 0],
                  [W, H, 0],
                  [0, H, 0],
                ])}
              />
            </clipPath>
          </defs>
          <polygon
            points={projectPoly(iso, [
              [0, 0, 0],
              [W, 0, 0],
              [W, H, 0],
              [0, H, 0],
            ])}
            fill="url(#interior-warm-glow)"
            stroke="#4A3728"
            strokeWidth="1.6"
          />
          {/* Continuous 2D Heat-Diffusion Gradient Field rendered as a cached smooth bitmap (0ms runtime blur overhead!) */}
          {thermalFloorUrl && (
            <image
              href={thermalFloorUrl}
              x={0}
              y={0}
              width={W}
              height={H}
              preserveAspectRatio="none"
              transform={
                isIso
                  ? `matrix(${-iso.isoScaleX} ${iso.isoScaleY} ${iso.isoScaleX} ${iso.isoScaleY} ${iso.originX} ${iso.originY})`
                  : `matrix(${iso.topScale} 0 0 ${iso.topScale} ${iso.originX} ${iso.originY})`
              }
              opacity={0.44}
              clipPath="url(#hall-floor-clip)"
              className="pointer-events-none"
            />
          )}
          {/* Warm chandelier & foyer golden ambient floor pools */}
          {[
            [W / 2, H * 0.25, 175],
            [W / 2, H * 0.50, 205],
            [W / 2, H * 0.75, 180],
            [W * 0.25, H * 0.44, 165],
            [W * 0.75, H * 0.44, 165],
          ].map(([gx, gy, rad], i) => {
            const fp = projectPoint(iso, gx, gy, 0);
            return (
              <ellipse
                key={`gpool-${i}`}
                cx={fp.x}
                cy={fp.y}
                rx={rad}
                ry={rad * 0.62}
                fill="url(#chandelier-floor-pool)"
                className="pointer-events-none"
              />
            );
          })}

          {/* Subtle Isometric / Top-Down Floor Tile Grid Lines */}
          <g opacity="0.28" className="pointer-events-none">
            {Array.from({ length: Math.floor(W / 2) - 1 }, (_, i) => {
              const gx = (i + 1) * 2;
              const a = projectPoint(iso, gx, 0, 0);
              const b = projectPoint(iso, gx, H, 0);
              return <line key={`tx-${gx}`} x1={a.x} y1={a.y} x2={b.x} y2={b.y} stroke="#C7B293" strokeWidth="0.8" />;
            })}
            {Array.from({ length: Math.floor(H / 2) - 1 }, (_, i) => {
              const gy = (i + 1) * 2;
              const a = projectPoint(iso, 0, gy, 0);
              const b = projectPoint(iso, W, gy, 0);
              return <line key={`ty-${gy}`} x1={a.x} y1={a.y} x2={b.x} y2={b.y} stroke="#C7B293" strokeWidth="0.8" />;
            })}
          </g>

          {/* Ornate Patterned Royal Carpet Runner leading from South Entrance to North Mandap */}
          <polygon
            points={projectPoly(iso, [
              [W / 2 - 2.6, 2.5, 0],
              [W / 2 + 2.6, 2.5, 0],
              [W / 2 + 2.6, H - 0.15, 0],
              [W / 2 - 2.6, H - 0.15, 0],
            ])}
            fill="#DFC4A6"
            stroke="#9C6B43"
            strokeWidth="1.1"
          />
          <polygon
            points={projectPoly(iso, [
              [W / 2 - 2.0, 2.8, 0],
              [W / 2 + 2.0, 2.8, 0],
              [W / 2 + 2.0, H - 0.35, 0],
              [W / 2 - 2.0, H - 0.35, 0],
            ])}
            fill="#8D2B3E"
            fillOpacity="0.86"
            stroke="#D9A952"
            strokeWidth="1.1"
            strokeDasharray="6 3"
          />

          {/* Ornate Rangoli Floral Mandala inside Grand Foyer */}
          {(() => {
            const rc = projectPoint(iso, W / 2, H - 2.2, 0);
            const rrx = isIso ? 32 : 28;
            const rry = isIso ? 19 : 28;
            return (
              <g transform={`translate(${rc.x}, ${rc.y})`} opacity="0.94" className="pointer-events-none">
                {[0, 45, 90, 135, 180, 225, 270, 315].map((deg) => {
                  const rad = (deg * Math.PI) / 180;
                  const px = Math.cos(rad) * (rrx * 0.92);
                  const py = Math.sin(rad) * (rry * 0.92);
                  return (
                    <circle
                      key={deg}
                      cx={px}
                      cy={py}
                      r={isIso ? 4.4 : 4.2}
                      fill={deg % 90 === 0 ? "#F59E0B" : "#EA580C"}
                      stroke="#FEF3C7"
                      strokeWidth="0.7"
                    />
                  );
                })}
                <ellipse cx={0} cy={0} rx={rrx} ry={rry} fill="#7F1D3A" stroke="#FBBF24" strokeWidth="1.6" />
                <ellipse cx={0} cy={0} rx={rrx * 0.64} ry={rry * 0.64} fill="#EA580C" stroke="#FEF3C7" strokeWidth="1.1" />
                <ellipse cx={0} cy={0} rx={rrx * 0.34} ry={rry * 0.34} fill="#15803D" stroke="#FDE68A" strokeWidth="0.8" />
                <ellipse cx={0} cy={0} rx={rrx * 0.16} ry={rry * 0.16} fill="#FCD34D" />
              </g>
            );
          })()}

          {/* Brass Shaadi Urli Flower & Diya Bowls lining the Royal Carpet */}
          {[H * 0.24, H * 0.50, H * 0.76].map((uy, idx) =>
            [-1, 1].map((side) => {
              const up = projectPoint(iso, W / 2 + side * 2.8, uy, 0);
              return (
                <g key={`urli-${idx}-${side}`} transform={`translate(${up.x}, ${up.y})`} className="pointer-events-none">
                  <ellipse cx={0} cy={1.8} rx={7.5} ry={4.5} fill="#4A3728" opacity="0.22" />
                  <ellipse cx={0} cy={0} rx={6.8} ry={4.0} fill="#D97706" stroke="#78350F" strokeWidth="0.9" />
                  <ellipse cx={0} cy={-0.6} rx={5.3} ry={3.0} fill="#FEF3C7" />
                  <circle cx={-1.8} cy={-0.8} r={1.4} fill="#EA580C" />
                  <circle cx={1.8} cy={-0.5} r={1.4} fill="#F59E0B" />
                  <circle cx={0} cy={-1.3} r={1.5} fill="#FEF08A" className="anim-diya" />
                </g>
              );
            })
          )}

          {/* Back Walls (North y=0 & West x=0) in Isometric Cutaway Mode */}
          {isIso && (
            <g>
              {/* North Wall Outer Thickness + Interior Face */}
              <polygon
                points={projectPoly(iso, [
                  [0, -wallT, backWallH],
                  [W, -wallT, backWallH],
                  [W, 0, backWallH],
                  [0, 0, backWallH],
                ])}
                fill="#D6C6AC"
                stroke="#4A3728"
                strokeWidth="1.2"
              />
              {/* Crisp fresh snow blanket capping the North exterior parapet */}
              <polygon
                points={projectPoly(iso, [
                  [0, -wallT * 0.92, backWallH + 0.04],
                  [W, -wallT * 0.92, backWallH + 0.04],
                  [W, -0.06, backWallH + 0.04],
                  [0, -0.06, backWallH + 0.04],
                ])}
                fill="#F0F8FF"
                opacity="0.9"
              />
              <polygon
                points={projectPoly(iso, [
                  [0, 0, 0],
                  [W, 0, 0],
                  [W, 0, backWallH],
                  [0, 0, backWallH],
                ])}
                fill="#EFE5D2"
                stroke="#4A3728"
                strokeWidth="1.3"
              />
              {/* Delicate icicles glimmering along the North top inner lip */}
              {Array.from({ length: 14 }, (_, ii) => {
                const ix = (W / 15) * (ii + 1);
                if (ix > W / 2 - 4.5 && ix < W / 2 + 4.5) return null;
                const ip = projectPoint(iso, ix, 0.03, backWallH);
                const len = 5 + (ii % 3) * 2.8;
                return (
                  <polygon
                    key={`ic-n-${ii}`}
                    points={`${ip.x - 1.6},${ip.y} ${ip.x + 1.6},${ip.y} ${ip.x},${ip.y + len}`}
                    fill="#E0F2FE"
                    opacity="0.82"
                  />
                );
              })}
              {/* Timber-Truss Gable over Mandap (North center) */}
              <polygon
                points={projectPoly(iso, [
                  [W / 2 - 4.2, -wallT, backWallH],
                  [W / 2, -wallT * 0.5, backWallH + 2.0],
                  [W / 2 + 4.2, -wallT, backWallH],
                ])}
                fill="#E3D2B7"
                stroke="#4A3728"
                strokeWidth="1.4"
              />
              {/* Snow-capped ridge along Mandap gable roof */}
              {(() => {
                const gl = projectPoint(iso, W / 2 - 4.2, -wallT, backWallH);
                const gp = projectPoint(iso, W / 2, -wallT * 0.5, backWallH + 2.02);
                const gr = projectPoint(iso, W / 2 + 4.2, -wallT, backWallH);
                return (
                  <polyline
                    points={`${gl.x},${gl.y - 1.5} ${gp.x},${gp.y - 2} ${gr.x},${gr.y - 1.5}`}
                    fill="none"
                    stroke="#F4F9FF"
                    strokeWidth="4.2"
                    strokeLinecap="round"
                    strokeLinejoin="round"
                  />
                );
              })()}
              <polygon
                points={projectPoly(iso, [
                  [W / 2 - 3.3, 0, backWallH + 0.1],
                  [W / 2, 0, backWallH + 1.55],
                  [W / 2 + 3.3, 0, backWallH + 0.1],
                ])}
                fill="#C49A6C"
                fillOpacity="0.4"
                stroke="#5C4430"
                strokeWidth="1.1"
              />

              {/* West Wall Outer Thickness + Interior Face */}
              <polygon
                points={projectPoly(iso, [
                  [-wallT, 0, backWallH],
                  [0, 0, backWallH],
                  [0, H, backWallH],
                  [-wallT, H, backWallH],
                ])}
                fill="#D6C6AC"
                stroke="#4A3728"
                strokeWidth="1.2"
              />
              {/* Crisp fresh snow blanket capping the West exterior parapet */}
              <polygon
                points={projectPoly(iso, [
                  [-wallT * 0.92, 0, backWallH + 0.04],
                  [-0.06, 0, backWallH + 0.04],
                  [-0.06, H, backWallH + 0.04],
                  [-wallT * 0.92, H, backWallH + 0.04],
                ])}
                fill="#F0F8FF"
                opacity="0.9"
              />
              <polygon
                points={projectPoly(iso, [
                  [0, 0, 0],
                  [0, H, 0],
                  [0, H, backWallH],
                  [0, 0, backWallH],
                ])}
                fill="#E7DAC2"
                stroke="#4A3728"
                strokeWidth="1.3"
              />
              {/* Delicate icicles glimmering along the West top inner lip */}
              {Array.from({ length: 11 }, (_, ii) => {
                const iy = (H / 12) * (ii + 1);
                const ip = projectPoint(iso, 0.03, iy, backWallH);
                const len = 4.5 + (ii % 3) * 2.4;
                return (
                  <polygon
                    key={`ic-w-${ii}`}
                    points={`${ip.x - 1.5},${ip.y} ${ip.x + 1.5},${ip.y} ${ip.x},${ip.y + len}`}
                    fill="#E0F2FE"
                    opacity="0.8"
                  />
                );
              })}
            </g>
          )}

          {/* Windows & Doors along North & West Back Walls */}
          {venue.openings.map(renderBackWallOpening)}

          {/* Warm Brass Wall Sconces casting Golden Light Cones on Back Walls */}
          {isIso &&
            [
              { wall: "north" as const, s: W * 0.24 },
              { wall: "north" as const, s: W * 0.76 },
              { wall: "west" as const, s: H * 0.36 },
              { wall: "west" as const, s: H * 0.64 },
            ].map((sc, i) => {
              const p =
                sc.wall === "north"
                  ? projectPoint(iso, sc.s, 0.12, 2.2)
                  : projectPoint(iso, 0.12, sc.s, 2.2);
              return (
                <g key={`sconce-${i}`} className="pointer-events-none">
                  <circle cx={p.x} cy={p.y} r={26} fill="url(#chandelier-floor-pool)" className="anim-diya" />
                  <circle cx={p.x} cy={p.y} r={3.6} fill="#FEF08A" stroke="#B45309" strokeWidth="1" />
                </g>
              );
            })}

          {/* Festive Pine + Marigold + Fairy-Light Garlands along North & West Interior Walls */}
          {isIso &&
            [
              [W * 0.08, 0.14, W * 0.34, 0.14, 2.75],
              [W * 0.66, 0.14, W * 0.92, 0.14, 2.75],
              [0.14, H * 0.12, 0.14, H * 0.42, 2.75],
              [0.14, H * 0.56, 0.14, H * 0.86, 2.75],
            ].map(([x1, y1, x2, y2, z], gIdx) => {
              const p1 = projectPoint(iso, x1, y1, z);
              const p2 = projectPoint(iso, x2, y2, z);
              const mx = (p1.x + p2.x) / 2;
              const my = (p1.y + p2.y) / 2 + 16;
              return (
                <g key={`garland-${gIdx}`} className="pointer-events-none">
                  <path d={`M ${p1.x} ${p1.y} Q ${mx} ${my} ${p2.x} ${p2.y}`} fill="none" stroke="#166534" strokeWidth="5.2" strokeLinecap="round" />
                  <path d={`M ${p1.x} ${p1.y} Q ${mx} ${my} ${p2.x} ${p2.y}`} fill="none" stroke="#F59E0B" strokeWidth="1.5" strokeDasharray="3 7" strokeLinecap="round" />
                  {[0.18, 0.38, 0.5, 0.62, 0.82].map((t, bi) => {
                    const u = 1 - t;
                    const gx = u * u * p1.x + 2 * u * t * mx + t * t * p2.x;
                    const gy = u * u * p1.y + 2 * u * t * my + t * t * p2.y;
                    const isMarigold = bi % 2 === 1;
                    return (
                      <g key={bi}>
                        <circle cx={gx} cy={gy} r={isMarigold ? 3.2 : 2.5} fill={isMarigold ? "#F59E0B" : "#DC2626"} stroke="#78350F" strokeWidth="0.4" />
                        <circle cx={gx} cy={gy - 1.5} r={1.8} fill="#FEF08A" className="anim-diya" />
                      </g>
                    );
                  })}
                </g>
              );
            })}

          {/* Four Decorated Winter Christmas Trees with Shaadi Gifts in Hall Corners */}
          {[
            [1.35, 1.45],
            [W - 1.35, 1.45],
            [1.35, H - 1.55],
            [W - 1.35, H - 1.55],
          ].map(([tx, ty], tIdx) => {
            const base = projectPoint(iso, tx, ty, 0);
            const s = isIso ? 1.05 : 0.72;
            return (
              <g key={`xmas-tree-${tIdx}`} transform={`translate(${base.x}, ${base.y}) scale(${s})`} className="pointer-events-none">
                <ellipse cx={2} cy={3} rx={17} ry={9} fill="#1E293B" opacity="0.24" />
                {/* Wrapped gift boxes under tree */}
                <rect x={-13} y={-4} width={7} height={5.5} rx={1} fill="#B91C1C" stroke="#4A3728" strokeWidth="0.7" />
                <line x1={-9.5} y1={-4} x2={-9.5} y2={1.5} stroke="#FDE047" strokeWidth="1.2" />
                <rect x={6} y={-3} width={6.5} height={5} rx={1} fill="#D97706" stroke="#4A3728" strokeWidth="0.7" />
                <line x1={9.2} y1={-3} x2={9.2} y2={2} stroke="#FFFBEB" strokeWidth="1.1" />
                {/* Brass pot & trunk */}
                <rect x={-4.5} y={-6} width={9} height={7} rx={1.5} fill="#B45309" stroke="#451A03" strokeWidth="0.8" />
                {/* 3 tiered frosted evergreen pine layers */}
                <polygon points="0,-24 -15,-5 15,-5" fill="#14532D" stroke="#0F172A" strokeWidth="0.9" />
                <polygon points="0,-34 -12,-14 12,-14" fill="#166534" stroke="#0F172A" strokeWidth="0.9" />
                <polygon points="0,-43 -8.5,-24 8.5,-24" fill="#15803D" stroke="#0F172A" strokeWidth="0.9" />
                {/* Subtle winter snow frosting along boughs */}
                <path d="M -8 -24 Q 0 -22 8 -24" fill="none" stroke="#F8FAFC" strokeWidth="1.5" strokeLinecap="round" opacity="0.85" />
                <path d="M -11 -14 Q 0 -11.5 11 -14" fill="none" stroke="#F8FAFC" strokeWidth="1.5" strokeLinecap="round" opacity="0.82" />
                {/* Crimson & gold Christmas ornaments + twinkling fairy bulbs */}
                <circle cx={-5} cy={-10} r={1.8} fill="#DC2626" />
                <circle cx={5.5} cy={-11} r={1.8} fill="#FBBF24" />
                <circle cx={-3.5} cy={-19} r={1.7} fill="#FBBF24" />
                <circle cx={4} cy={-20} r={1.7} fill="#DC2626" />
                <circle cx={0} cy={-29} r={1.6} fill="#FEF08A" className="anim-diya" />
                {/* Golden Star Topper */}
                <circle cx={0} cy={-44} r={7} fill="#FBBF24" opacity="0.28" className="anim-diya" />
                <polygon points="0,-48 1.5,-44.5 5,-44 2.2,-41.8 3,-38.5 0,-40.5 -3,-38.5 -2.2,-41.8 -5,-44 -1.5,-44.5" fill="#FDE047" stroke="#B45309" strokeWidth="0.6" />
              </g>
            );
          })}

          {/* Raised Royal Shaadi Mandap Stage & 4-Pillar Canopy (North Center) */}
          <g>
            {/* Stage Platform Top */}
            <polygon
              points={projectPoly(iso, [
                [W / 2 - 4.0, 0.2, isIso ? 0.5 : 0],
                [W / 2 + 4.0, 0.2, isIso ? 0.5 : 0],
                [W / 2 + 4.0, 2.35, isIso ? 0.5 : 0],
                [W / 2 - 4.0, 2.35, isIso ? 0.5 : 0],
              ])}
              fill="#EAD8B8"
              stroke="#4A3728"
              strokeWidth="1.3"
            />
            {isIso && (
              <>
                {/* Stage Front Vertical Step */}
                <polygon
                  points={projectPoly(iso, [
                    [W / 2 - 4.0, 2.35, 0],
                    [W / 2 + 4.0, 2.35, 0],
                    [W / 2 + 4.0, 2.35, 0.5],
                    [W / 2 - 4.0, 2.35, 0.5],
                  ])}
                  fill="#C8B18B"
                  stroke="#4A3728"
                  strokeWidth="1.1"
                />
                {/* Stage Side Vertical Step */}
                <polygon
                  points={projectPoly(iso, [
                    [W / 2 + 4.0, 0.2, 0],
                    [W / 2 + 4.0, 2.35, 0],
                    [W / 2 + 4.0, 2.35, 0.5],
                    [W / 2 + 4.0, 0.2, 0.5],
                  ])}
                  fill="#B89E75"
                  stroke="#4A3728"
                  strokeWidth="1.1"
                />
              </>
            )}
            {/* Stage Crimson Carpet */}
            <polygon
              points={projectPoly(iso, [
                [W / 2 - 3.2, 0.35, isIso ? 0.52 : 0],
                [W / 2 + 3.2, 0.35, isIso ? 0.52 : 0],
                [W / 2 + 3.2, 2.15, isIso ? 0.52 : 0],
                [W / 2 - 3.2, 2.15, isIso ? 0.52 : 0],
              ])}
              fill="#9B2C3E"
              fillOpacity="0.92"
              stroke="#E2BA64"
              strokeWidth="1.1"
            />
            {/* Royal Sofa, Bride & Groom Silhouettes, Sacred Havan Kund & 4-Pillar Marigold Mandap */}
            {(() => {
              const sc = projectPoint(iso, W / 2, 1.0, isIso ? 0.57 : 0);
              const bridePt = projectPoint(iso, W / 2 - 0.55, 1.05, isIso ? 0.62 : 0);
              const groomPt = projectPoint(iso, W / 2 + 0.55, 1.05, isIso ? 0.62 : 0);
              const havanPt = projectPoint(iso, W / 2, 1.75, isIso ? 0.55 : 0);
              const lbl = projectPoint(iso, W / 2, 2.15, isIso ? 0.55 : 0);
              const pillars = [
                [W / 2 - 3.1, 0.45],
                [W / 2 + 3.1, 0.45],
                [W / 2 - 3.1, 2.05],
                [W / 2 + 3.1, 2.05],
              ];
              return (
                <g className="pointer-events-none">
                  <ellipse cx={sc.x} cy={sc.y} rx={24} ry={11} fill="#FDE68A" stroke="#78350F" strokeWidth="1.2" />
                  <circle cx={sc.x - 18} cy={sc.y - 3} r={3.8} fill="#F59E0B" />
                  <circle cx={sc.x + 18} cy={sc.y - 3} r={3.8} fill="#F59E0B" />

                  {/* Bride & Groom on Mandap */}
                  {isIso && (
                    <>
                      <g transform={`translate(${bridePt.x}, ${bridePt.y})`}>
                        <CharacterSprite
                          styleInfo={{
                            ...deriveCharacterStyle("shaadi-bride", { overrideColor: "#BE123C" }),
                            isSaree: true,
                            accentColor: "#FDE047",
                            hasBunFlower: true,
                            hasTurban: false,
                          }}
                          scale={1.15}
                          facing="right"
                          pose="sit-front"
                        />
                      </g>
                      <g transform={`translate(${groomPt.x}, ${groomPt.y})`}>
                        <CharacterSprite
                          styleInfo={{
                            ...deriveCharacterStyle("shaadi-groom", { overrideColor: "#FFFBEB" }),
                            isSaree: false,
                            hasTurban: true,
                            turbanColor: "#9F1239",
                            accentColor: "#D97706",
                          }}
                          scale={1.18}
                          facing="left"
                          pose="sit-front"
                        />
                      </g>
                    </>
                  )}

                  {/* Sacred Brass Havan Kund & Kalash Pots */}
                  <ellipse cx={havanPt.x} cy={havanPt.y} rx={7} ry={4.2} fill="#B45309" stroke="#451A03" strokeWidth="0.9" />
                  <circle cx={havanPt.x} cy={havanPt.y - 2} r={2.8} fill="#F59E0B" className="anim-diya" />
                  <circle cx={havanPt.x} cy={havanPt.y - 3.2} r={1.6} fill="#FEF08A" />

                  {/* 4 Carved Mandap Pillars + Draped Marigold Canopy */}
                  {isIso &&
                    pillars.map(([px, py], pi) => {
                      const pb = projectPoint(iso, px, py, 0.52);
                      const pt = projectPoint(iso, px, py, 2.35);
                      return (
                        <g key={pi}>
                          <line x1={pb.x} y1={pb.y} x2={pt.x} y2={pt.y} stroke="#B45309" strokeWidth="3.2" />
                          <line x1={pb.x} y1={pb.y} x2={pt.x} y2={pt.y} stroke="#FDE68A" strokeWidth="1.2" />
                          <circle cx={pt.x} cy={pt.y} r={3.6} fill="#F59E0B" stroke="#78350F" strokeWidth="0.6" />
                        </g>
                      );
                    })}
                  {isIso && (
                    <g>
                      <polygon
                        points={projectPoly(iso, [
                          [W / 2 - 3.2, 0.4, 2.35],
                          [W / 2 + 3.2, 0.4, 2.35],
                          [W / 2 + 3.2, 2.1, 2.35],
                          [W / 2 - 3.2, 2.1, 2.35],
                        ])}
                        fill="#881337"
                        fillOpacity="0.62"
                        stroke="#FBBF24"
                        strokeWidth="1.4"
                      />
                      {/* Front Marigold Toran Garland along Mandap Canopy */}
                      {(() => {
                        const fl = projectPoint(iso, W / 2 - 3.1, 2.08, 2.32);
                        const fr = projectPoint(iso, W / 2 + 3.1, 2.08, 2.32);
                        const fmx = (fl.x + fr.x) / 2;
                        const fmy = (fl.y + fr.y) / 2 + 12;
                        return (
                          <>
                            <path d={`M ${fl.x} ${fl.y} Q ${fmx} ${fmy} ${fr.x} ${fr.y}`} fill="none" stroke="#F59E0B" strokeWidth="3.6" strokeDasharray="3.5 2.5" strokeLinecap="round" />
                            <path d={`M ${fl.x} ${fl.y} Q ${fmx} ${fmy} ${fr.x} ${fr.y}`} fill="none" stroke="#DC2626" strokeWidth="1.4" strokeDasharray="2 8" strokeLinecap="round" />
                          </>
                        );
                      })()}
                    </g>
                  )}

                  <text
                    x={lbl.x}
                    y={lbl.y + 8}
                    textAnchor="middle"
                    fontSize="8.2"
                    fontWeight="700"
                    letterSpacing="0.14em"
                    fill="#FEF3C7"
                  >
                    SHAADI MANDAP STAGE
                  </text>
                </g>
              );
            })()}
          </g>

          {/* Buffet & Mithai Counter Alcove along North-East Perimeter + DJ Booth (North-West) + Samovar Bar (West) + Photo Arch (East) */}
          <g className="pointer-events-none">
            <polygon
              points={projectPoly(iso, [
                [W * 0.65, 0.25, isIso ? 0.45 : 0],
                [W * 0.77, 0.25, isIso ? 0.45 : 0],
                [W * 0.77, 1.15, isIso ? 0.45 : 0],
                [W * 0.65, 1.15, isIso ? 0.45 : 0],
              ])}
              fill="#FFFDF7"
              stroke="#4A3728"
              strokeWidth="1.1"
            />
            {isIso && (
              <polygon
                points={projectPoly(iso, [
                  [W * 0.65, 1.15, 0],
                  [W * 0.77, 1.15, 0],
                  [W * 0.77, 1.15, 0.45],
                  [W * 0.65, 1.15, 0.45],
                ])}
                fill="#E3D2B7"
                stroke="#4A3728"
                strokeWidth="1"
              />
            )}
            {[0.675, 0.71, 0.745].map((fx, i) => {
              const bp = projectPoint(iso, W * fx, 0.7, isIso ? 0.5 : 0);
              return (
                <ellipse
                  key={i}
                  cx={bp.x}
                  cy={bp.y}
                  rx={6}
                  ry={3.4}
                  fill="#E5B95C"
                  stroke="#5C4430"
                  strokeWidth="0.9"
                />
              );
            })}

            {/* North-West DJ Booth & Sound Stage (Mirrored cleanly opposite Buffet) */}
            <g>
              {/* Soft spotlight wash on floor in front of DJ booth */}
              {(() => {
                const spot = projectPoint(iso, W * 0.275, 1.65, 0.02);
                return (
                  <>
                    <ellipse cx={spot.x - 16} cy={spot.y} rx={24} ry={12} fill="#EC4899" opacity="0.14" className="anim-diya" />
                    <ellipse cx={spot.x + 16} cy={spot.y} rx={24} ry={12} fill="#38BDF8" opacity="0.14" className="anim-diya" />
                  </>
                );
              })()}
              {/* Raised DJ Console Desk */}
              <polygon
                points={projectPoly(iso, [
                  [W * 0.22, 0.3, isIso ? 0.58 : 0],
                  [W * 0.33, 0.3, isIso ? 0.58 : 0],
                  [W * 0.33, 1.15, isIso ? 0.58 : 0],
                  [W * 0.22, 1.15, isIso ? 0.58 : 0],
                ])}
                fill="#1F1624"
                stroke="#D4AF37"
                strokeWidth="1.2"
              />
              {isIso && (
                <polygon
                  points={projectPoly(iso, [
                    [W * 0.22, 1.15, 0],
                    [W * 0.33, 1.15, 0],
                    [W * 0.33, 1.15, 0.58],
                    [W * 0.22, 1.15, 0.58],
                  ])}
                  fill="#4A1221"
                  stroke="#D4AF37"
                  strokeWidth="1"
                />
              )}
              {/* Dual Turntables + Neon EQ Mixer */}
              {[0.245, 0.305].map((tx, ti) => {
                const tp = projectPoint(iso, W * tx, 0.72, isIso ? 0.61 : 0);
                return (
                  <g key={`tt-${ti}`}>
                    <ellipse cx={tp.x} cy={tp.y} rx={6.2} ry={3.8} fill="#0F172A" stroke="#94A3B8" strokeWidth="0.9" />
                    <ellipse cx={tp.x} cy={tp.y} rx={2.2} ry={1.4} fill="#F59E0B" />
                  </g>
                );
              })}
              {(() => {
                const mixPt = projectPoint(iso, W * 0.275, 0.72, isIso ? 0.62 : 0);
                const djChar = projectPoint(iso, W * 0.275, 0.34, isIso ? 0.52 : 0);
                const djLbl = projectPoint(iso, W * 0.275, 1.38, 0.04);
                return (
                  <>
                    <rect x={mixPt.x - 6} y={mixPt.y - 3} width={12} height={6} rx={1} fill="#1E293B" stroke="#38BDF8" strokeWidth="0.8" />
                    <circle cx={mixPt.x - 3} cy={mixPt.y} r={1} fill="#F43F5E" className="anim-diya" />
                    <circle cx={mixPt.x} cy={mixPt.y} r={1} fill="#22C55E" className="anim-diya" />
                    <circle cx={mixPt.x + 3} cy={mixPt.y} r={1} fill="#38BDF8" className="anim-diya" />
                    {isIso && (
                      <g transform={`translate(${djChar.x}, ${djChar.y})`}>
                        <CharacterSprite
                          styleInfo={{
                            ...deriveCharacterStyle("shaadi-dj", { overrideColor: "#7C3AED" }),
                            accentColor: "#FDE047",
                          }}
                          scale={1.12}
                          facing="right"
                          pose="walk"
                          walkPhase={0.3}
                          laughing
                        />
                        {/* DJ Headphones */}
                        <path d="M -3.8 -19.5 A 3.8 3.8 0 0 1 3.8 -19.5" fill="none" stroke="#38BDF8" strokeWidth="1.4" />
                      </g>
                    )}
                    <text
                      x={djLbl.x}
                      y={djLbl.y + 4}
                      textAnchor="middle"
                      fontSize="6.8"
                      fontWeight="700"
                      letterSpacing="0.14em"
                      fill="#4A1221"
                    >
                      DJ BOOTH ♪
                    </text>
                  </>
                );
              })()}
              {/* Two Flanking Tall PA Speaker Stacks */}
              {[W * 0.205, W * 0.345].map((sx, si) => {
                const sb = projectPoint(iso, sx, 0.72, 0);
                const st = projectPoint(iso, sx, 0.72, isIso ? 1.1 : 0);
                return (
                  <g key={`spk-${si}`}>
                    <rect
                      x={st.x - 5.5}
                      y={st.y - 4}
                      width={11}
                      height={Math.max(9, sb.y - st.y + 5)}
                      rx={1.5}
                      fill="#0F172A"
                      stroke="#D4AF37"
                      strokeWidth="0.9"
                    />
                    <circle cx={st.x} cy={st.y + 1.5} r={2.4} fill="#334155" stroke="#94A3B8" strokeWidth="0.6" />
                    <circle cx={st.x} cy={st.y + 7.5} r={3.2} fill="#1E293B" stroke="#F59E0B" strokeWidth="0.6" />
                  </g>
                );
              })}
            </g>

            {/* West Side Brass Samovar Chai & Mithai Counter tucked cleanly in corridor */}
            <polygon
              points={projectPoly(iso, [
                [0.25, H * 0.36, isIso ? 0.45 : 0],
                [1.15, H * 0.36, isIso ? 0.45 : 0],
                [1.15, H * 0.50, isIso ? 0.45 : 0],
                [0.25, H * 0.50, isIso ? 0.45 : 0],
              ])}
              fill="#FFFDF7"
              stroke="#4A3728"
              strokeWidth="1.1"
            />
            {isIso && (
              <polygon
                points={projectPoly(iso, [
                  [1.15, H * 0.36, 0],
                  [1.15, H * 0.50, 0],
                  [1.15, H * 0.50, 0.45],
                  [1.15, H * 0.36, 0.45],
                ])}
                fill="#D6C1A0"
                stroke="#4A3728"
                strokeWidth="0.9"
              />
            )}
            {(() => {
              const samovar = projectPoint(iso, 0.7, H * 0.4, isIso ? 0.55 : 0);
              const mithai = projectPoint(iso, 0.7, H * 0.46, isIso ? 0.5 : 0);
              return (
                <>
                  <ellipse cx={samovar.x} cy={samovar.y} rx={4.2} ry={5.5} fill="#B45309" stroke="#FDE68A" strokeWidth="0.9" />
                  <circle cx={samovar.x} cy={samovar.y - 5.5} r={2} fill="#F59E0B" />
                  <ellipse cx={mithai.x} cy={mithai.y} rx={5.5} ry={3.2} fill="#FBBF24" stroke="#78350F" strokeWidth="0.7" />
                  <circle cx={mithai.x - 2} cy={mithai.y} r={1.3} fill="#DC2626" />
                  <circle cx={mithai.x + 2} cy={mithai.y} r={1.3} fill="#16A34A" />
                </>
              );
            })()}

            {/* East Perimeter Floral Shaadi Photo-Booth Arch */}
            {(() => {
              const pTop = projectPoint(iso, W - 0.75, H * 0.45, 0);
              const pBot = projectPoint(iso, W - 0.75, H * 0.55, 0);
              const archTop = projectPoint(iso, W - 0.75, H * 0.5, isIso ? 1.8 : 0.2);
              return (
                <g>
                  <polygon
                    points={projectPoly(iso, [
                      [W - 1.25, H * 0.44, 0.03],
                      [W - 0.25, H * 0.44, 0.03],
                      [W - 0.25, H * 0.56, 0.03],
                      [W - 1.25, H * 0.56, 0.03],
                    ])}
                    fill="#9B2C3E"
                    fillOpacity="0.85"
                    stroke="#E2BA64"
                    strokeWidth="1"
                  />
                  <path
                    d={`M ${pTop.x} ${pTop.y} Q ${archTop.x} ${archTop.y - 16} ${pBot.x} ${pBot.y}`}
                    fill="none"
                    stroke="#166534"
                    strokeWidth="5"
                    strokeLinecap="round"
                  />
                  <path
                    d={`M ${pTop.x} ${pTop.y} Q ${archTop.x} ${archTop.y - 16} ${pBot.x} ${pBot.y}`}
                    fill="none"
                    stroke="#F59E0B"
                    strokeWidth="3.2"
                    strokeDasharray="3 3"
                    strokeLinecap="round"
                  />
                  <circle cx={archTop.x} cy={archTop.y - 10} r={2.2} fill="#FEF08A" className="anim-diya" />
                </g>
              );
            })()}
          </g>

          {/* Keep-Out Areas around Aisles, Stages & Hall Fixtures in Table Drag Mode */}
          {venueEditMode && (
            <g className="pointer-events-none">
              {hallExclusionZones.map((z) => {
                const isBlocked = dragTableBlocked?.blockingZoneId === z.id;
                const pad = Math.max(0.2, z.clearance - venue.table_radius * 0.45);
                return (
                  <polygon
                    key={`keepout-${z.id}`}
                    points={projectPoly(iso, [
                      [Math.max(0.1, z.x1 - pad), Math.max(0.1, z.y1 - pad), 0.03],
                      [Math.min(W - 0.1, z.x2 + pad), Math.max(0.1, z.y1 - pad), 0.03],
                      [Math.min(W - 0.1, z.x2 + pad), Math.min(H - 0.1, z.y2 + pad), 0.03],
                      [Math.max(0.1, z.x1 - pad), Math.min(H - 0.1, z.y2 + pad), 0.03],
                    ])}
                    fill={isBlocked ? "#EF4444" : "#0284C7"}
                    fillOpacity={isBlocked ? 0.22 : 0.07}
                    stroke={isBlocked ? "#DC2626" : "#0284C7"}
                    strokeWidth={isBlocked ? 2.2 : 1.1}
                    strokeDasharray="5 4"
                    opacity={isBlocked ? 0.95 : 0.55}
                  />
                );
              })}
            </g>
          )}

          {/* Grand Round Tables (Depth-Sorted Back-to-Front) */}
          {depthSortedTables.map((t) => {
            const effectiveTable =
              draggingTableId === t.table_id && dragTablePos
                ? { ...t, x: dragTablePos.x, y: dragTablePos.y }
                : t;
            const tableGuests = guestsByTable.get(t.table_id) ?? [];
            const highlightedGuest =
              selectedGuestId && tableGuests.some((g) => g.guest_id === selectedGuestId)
                ? selectedGuestId
                : tableGuests.find((g) => matchingGuestIds.has(g.guest_id))?.guest_id ?? null;

            return (
              <TableNode
                key={t.table_id}
                table={effectiveTable}
                iso={iso}
                tableRadius={venue.table_radius}
                thresholds={venue.thresholds}
                guestsAtTable={tableGuests}
                isSelected={selectedTableId === t.table_id}
                isTableHovered={hoveredTableId === t.table_id}
                isSearchHighlighted={searchHighlightTableIds.has(t.table_id)}
                highlightedGuestId={highlightedGuest}
                hoveredGuestId={hoveredGuestInfo?.guest.guest_id ?? null}
                animatingGuestIds={animatingGuestIds}
                venueEditMode={venueEditMode}
                isTableDragActive={draggingTableId === t.table_id}
                isTableDragBlocked={
                  draggingTableId === t.table_id && Boolean(dragTableBlocked && !dragTableBlocked.valid)
                }
                isBlockingObstacle={dragTableBlocked?.blockingTableId === t.table_id}
                draggingGuestId={draggingGuestId}
                isDropHovered={dropHoverTableId === t.table_id}
                proposalDiffsForTable={diffsByTable.get(t.table_id)}
                onSelectTable={(tid) => onSelectTable(tid)}
                onSelectGuest={(gid, tid) => onSelectGuest(gid, tid)}
                onHoverGuest={(guest, tid) => {
                  if (guest && tid) {
                    setHoveredGuestInfo({ guest, tableId: tid });
                    setHoveredTableId(tid);
                  } else {
                    setHoveredGuestInfo(null);
                  }
                }}
                onHoverTable={(tid) => setHoveredTableId(tid)}
                onStartGuestDrag={(gid, fromTid, e) => {
                  dragClientPosRef.current = { x: e.clientX, y: e.clientY };
                  pendingDragGuestRef.current = {
                    guestId: gid,
                    fromTableId: fromTid,
                    startX: e.clientX,
                    startY: e.clientY,
                  };
                }}
                onDropOnTable={(targetTid) => {
                  pendingDragGuestRef.current = null;
                  if (draggingGuestId && targetTid !== dragFromTableId) {
                    onManualMoveGuest(draggingGuestId, targetTid);
                  }
                  setDraggingGuestId(null);
                  setDragFromTableId(null);
                  setDropHoverTableId(null);
                }}
                onManualMoveGuestDrop={(gid, targetTid) => onManualMoveGuest(gid, targetTid)}
                onHoverDropTable={(tid) => setDropHoverTableId(tid)}
                onStartTableDrag={(tid, e) => {
                  e.stopPropagation();
                  setDraggingTableId(tid);
                  setDragTablePos({ x: t.x, y: t.y });
                  lastValidTablePosRef.current = { x: t.x, y: t.y };
                  tableOriginPosRef.current = { x: t.x, y: t.y };
                  setDragTableBlocked(null);
                  onSelectTable(tid);
                }}
              />
            );
          })}

          {/* Repetitive Hallway Minglers, Chai Servers & Laughing/Talking Bubbles */}
          <AmbientWorldActors
            width={W}
            height={H}
            tableRadius={venue.table_radius}
            iso={iso}
            classifiedTables={classifiedTables}
            guests={guests}
            activePlan={activePlan}
            reducedMotion={reducedMotion}
          />

          {/* Low Front Cutaway Walls (South y=H & East x=W) — Never Obscure Front Tables */}
          {renderFrontCutawayWall("south")}
          {renderFrontCutawayWall("east")}

          {/* Decorative Hanging Chandeliers over the Central Carpet (Isometric Only) */}
          {isIso &&
            [H * 0.25, H * 0.50, H * 0.75].map((gy, idx) => {
              const p = projectPoint(iso, W / 2, gy, 3.6);
              const floor = projectPoint(iso, W / 2, gy, 0);
              return (
                <g key={idx} className="pointer-events-none">
                  <ellipse cx={floor.x} cy={floor.y} rx={68} ry={40} fill="url(#chandelier-floor-pool)" />
                  <line x1={p.x} y1={p.y - 26} x2={p.x} y2={p.y} stroke="#8C6D3F" strokeWidth="1.2" opacity="0.7" />
                  <ellipse cx={p.x} cy={p.y} rx={16} ry={7.5} fill="none" stroke="#C99A3B" strokeWidth="1.5" opacity="0.9" />
                  {[-11, -4, 4, 11].map((dx, i) => (
                    <g key={i}>
                      <circle cx={p.x + dx} cy={p.y + (i % 2 === 0 ? 1 : -1)} r={7} fill="#FBBF24" opacity="0.28" />
                      <circle
                        cx={p.x + dx}
                        cy={p.y + (i % 2 === 0 ? 1 : -1)}
                        r={2.5}
                        fill="#FEF08A"
                        className="anim-diya"
                      />
                    </g>
                  ))}
                </g>
              );
            })}

          {/* Drag Target Tether Arc */}
          {dragTetherPoints && (
            <g className="pointer-events-none">
              <path
                d={dragTetherPoints.d}
                fill="none"
                stroke="#10B981"
                strokeWidth="3"
                strokeDasharray="6 4"
                opacity="0.92"
              />
              <circle cx={dragTetherPoints.p1.x} cy={dragTetherPoints.p1.y} r="4.5" fill="#F59E0B" />
              <circle cx={dragTetherPoints.p2.x} cy={dragTetherPoints.p2.y} r="5.5" fill="#10B981" stroke="#ECFDF5" strokeWidth="1.5" />
            </g>
          )}

          {/* Relationship Constellation Threads */}
          {relationshipArcs.length > 0 && (
            <g className="pointer-events-none">
              {relationshipArcs.map((arc) => (
                <path
                  key={arc.key}
                  d={arc.d}
                  fill="none"
                  stroke={
                    arc.kind === "separated"
                      ? "#DC2626"
                      : "#D97706"
                  }
                  strokeWidth={arc.kind === "family" ? 1.5 : 2.3}
                  strokeDasharray={arc.kind === "separated" ? "5 4" : undefined}
                  opacity={arc.kind === "family" ? 0.52 : 0.9}
                />
              ))}
            </g>
          )}

          {/* Real-Time 60fps Animated Walking Guests Layer */}
          {activeWalks.length > 0 && (
            <g className="pointer-events-none">
              {activeWalks.map((w) => {
                const rawP = (animNowMs - w.startMs) / w.durationMs;
                if (rawP < 0) return null;
                const p = Math.min(1, rawP);
                const ease = easeInOutCubic(p);
                const x = evalQuadBezier(ease, w.fromX, w.ctrlX, w.toX);
                const y = evalQuadBezier(ease, w.fromY, w.ctrlY, w.toY);
                const color = guestGroupColor(w.guest);
                const isArrive = w.kind === "arrive";
                const showLabel = activeWalks.length <= 16;

                return (
                  <g key={`walk-${w.guest.guest_id}`}>
                    <path
                      d={`M ${w.fromX} ${w.fromY} Q ${w.ctrlX} ${w.ctrlY} ${w.toX} ${w.toY}`}
                      fill="none"
                      stroke={isArrive ? "#059669" : "#D97706"}
                      strokeWidth="2"
                      strokeDasharray="4 4"
                      opacity="0.78"
                    />
                    <g transform={`translate(${x}, ${y})`}>
                      <circle cx={0} cy={-4} r={12} fill={isArrive ? "#10B981" : "#F59E0B"} opacity="0.28" />
                      <CharacterSprite
                        styleInfo={deriveCharacterStyle(w.guest.guest_id, {
                          overrideColor: color,
                          isElder: w.guest.draught_free_required,
                        })}
                        scale={1.08}
                        facing={w.toX < x ? "left" : "right"}
                        pose="walk"
                        walkPhase={ease * Math.PI * 10}
                        wheelchair={w.guest.wheelchair_required}
                        laughing={isArrive}
                      />
                      {showLabel && (
                        <g transform="translate(0, -35)">
                          <rect
                            x={-36}
                            y={-7}
                            width={72}
                            height={12}
                            rx={6}
                            fill={isArrive ? "#065F46" : "#4A1221"}
                            stroke="#FDE68A"
                            strokeWidth="0.8"
                          />
                          <text
                            x={0}
                            y={1.5}
                            textAnchor="middle"
                            fontSize="6.4"
                            fontWeight="600"
                            fill="#FFFBEB"
                          >
                            {isArrive ? `+ ${w.guest.name.split(" ")[0]}` : w.guest.name.split(" ")[0]} → T
                            {w.toTableNumber}
                          </text>
                        </g>
                      )}
                    </g>
                  </g>
                );
              })}
            </g>
          )}
        </svg>
      </div>
    </div>
  );
};
