import type { VenueConfig } from "../types/wedding";

export interface ExclusionZone {
  id: string;
  label: string;
  kind: "aisle" | "decor" | "heater";
  x1: number;
  y1: number;
  x2: number;
  y2: number;
  clearance: number;
}

/** Compute rectangular keep-out zones for every hall fixture and walkway. */
export function getHallExclusionZones(venue: VenueConfig): ExclusionZone[] {
  const W = venue.width;
  const H = venue.height;
  const r = venue.table_radius;

  const zones: ExclusionZone[] = [
    {
      id: "aisle-carpet",
      label: "Central Royal Carpet Aisle",
      kind: "aisle",
      x1: W / 2 - 2.6,
      y1: 2.5,
      x2: W / 2 + 2.6,
      y2: H - 0.15,
      clearance: r + 0.9,
    },
    {
      id: "south-porch",
      label: "South Entrance Porch",
      kind: "aisle",
      x1: W / 2 - 5.5,
      y1: H - 4.0,
      x2: W / 2 + 5.5,
      y2: H,
      clearance: r + 1.0,
    },
    {
      id: "mandap-stage",
      label: "Shaadi Mandap Stage",
      kind: "decor",
      x1: W / 2 - 4.0,
      y1: 0.2,
      x2: W / 2 + 4.0,
      y2: 2.35,
      clearance: Math.max(0.85, r),
    },
    {
      id: "dj-booth",
      label: "DJ Booth & Speakers",
      kind: "decor",
      x1: W * 0.2,
      y1: 0.2,
      x2: W * 0.35,
      y2: 1.35,
      clearance: r + 0.4,
    },
    {
      id: "buffet-counter",
      label: "Buffet & Mithai Counter",
      kind: "decor",
      x1: W * 0.65,
      y1: 0.25,
      x2: W * 0.77,
      y2: 1.15,
      clearance: r + 0.4,
    },
    {
      id: "west-samovar",
      label: "Chai & Mithai Bar",
      kind: "decor",
      x1: 0.25,
      y1: H * 0.36,
      x2: 1.15,
      y2: H * 0.5,
      clearance: r + 0.4,
    },
    {
      id: "east-photobooth",
      label: "Shaadi Photo-Booth Arch",
      kind: "decor",
      x1: W - 1.25,
      y1: H * 0.44,
      x2: W - 0.25,
      y2: H * 0.56,
      clearance: r + 0.4,
    },
    {
      id: "tree-nw",
      label: "Corner Christmas Tree",
      kind: "decor",
      x1: 0.3,
      y1: 0.3,
      x2: 2.3,
      y2: 2.3,
      clearance: Math.max(0.85, r),
    },
    {
      id: "tree-ne",
      label: "Corner Christmas Tree",
      kind: "decor",
      x1: W - 2.3,
      y1: 0.3,
      x2: W - 0.3,
      y2: 2.3,
      clearance: Math.max(0.85, r),
    },
    {
      id: "tree-sw",
      label: "Corner Christmas Tree",
      kind: "decor",
      x1: 0.3,
      y1: H - 2.4,
      x2: 2.3,
      y2: H - 0.3,
      clearance: Math.max(0.85, r),
    },
    {
      id: "tree-se",
      label: "Corner Christmas Tree",
      kind: "decor",
      x1: W - 2.3,
      y1: H - 2.4,
      x2: W - 0.3,
      y2: H - 0.3,
      clearance: Math.max(0.85, r),
    },
  ];

  return zones;
}

export interface TablePlacementCheck {
  valid: boolean;
  reason?: string;
  blockingZoneId?: string;
  blockingTableId?: string;
}

/** Validate that a table center (x, y) clears walls, other tables, walkways, and decorations. */
export function checkTablePositionValid(
  venue: VenueConfig,
  tableId: string,
  x: number,
  y: number
): TablePlacementCheck {
  const r = venue.table_radius;
  const wallPad = Math.max(3.4, r + 2.2);
  if (x < wallPad || x > venue.width - wallPad || y < wallPad || y > venue.height - wallPad) {
    return { valid: false, reason: "Hall Perimeter Wall" };
  }

  const minTableSpacing = 2 * r + 2.0; // table circles + chairs + label clearance on both sides
  for (const other of venue.tables) {
    if (other.table_id === tableId) continue;
    const dist = Math.hypot(x - other.x, y - other.y);
    if (dist < minTableSpacing) {
      return {
        valid: false,
        reason: `Table T${other.table_number}`,
        blockingTableId: other.table_id,
      };
    }
  }

  for (const z of getHallExclusionZones(venue)) {
    const dx = Math.max(z.x1 - x, 0, x - z.x2);
    const dy = Math.max(z.y1 - y, 0, y - z.y2);
    if (Math.hypot(dx, dy) < z.clearance) {
      return {
        valid: false,
        reason: z.label,
        blockingZoneId: z.id,
      };
    }
  }

  return { valid: true };
}

/** Find a collision-free grid position when adding a new table in the hall. */
export function findOpenTablePosition(venue: VenueConfig): { x: number; y: number } {
  const step = 1.5;
  for (let y = 3.5; y <= venue.height - 3.5; y += step) {
    for (let x = 3.5; x <= venue.width - 3.5; x += step) {
      if (checkTablePositionValid(venue, "__new__", x, y).valid) {
        return { x: Number(x.toFixed(2)), y: Number(y.toFixed(2)) };
      }
    }
  }
  return { x: Number((venue.width * 0.25).toFixed(2)), y: Number((venue.height * 0.5).toFixed(2)) };
}
