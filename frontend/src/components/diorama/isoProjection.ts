export type DioramaViewMode = "isometric" | "topdown";

export interface IsoConfig {
  mode: DioramaViewMode;
  width: number;
  height: number;
  originX: number;
  originY: number;
  isoScaleX: number;
  isoScaleY: number;
  isoScaleZ: number;
  topScale: number;
}

export function createIsoConfig(
  width: number,
  height: number,
  mode: DioramaViewMode
): IsoConfig {
  // Expansive Google-Doodle architectural projection so even a 52x36 40-table estate reads crisply as you pan & explore
  const isoScaleX = 28.0;
  const isoScaleY = 17.5;
  const isoScaleZ = 25.0;
  const topScale = 44.0;

  if (mode === "topdown") {
    return {
      mode,
      width,
      height,
      originX: 250,
      originY: 170,
      isoScaleX,
      isoScaleY,
      isoScaleZ,
      topScale,
    };
  }

  const padX = 260;
  const padY = 165;
  return {
    mode,
    width,
    height,
    originX: padX + width * isoScaleX,
    originY: padY,
    isoScaleX,
    isoScaleY,
    isoScaleZ,
    topScale,
  };
}

export function getCanvasDimensions(cfg: IsoConfig): { totalW: number; totalH: number } {
  if (cfg.mode === "topdown") {
    return {
      totalW: cfg.width * cfg.topScale + 500,
      totalH: cfg.height * cfg.topScale + 340,
    };
  }
  const totalW = (cfg.width + cfg.height) * cfg.isoScaleX + 520;
  const totalH = (cfg.width + cfg.height) * cfg.isoScaleY + 340;
  return { totalW, totalH };
}

/**
 * Project 3D hall grid coordinates (gx, gy, gz) into 2D SVG coordinates.
 */
export function projectPoint(
  cfg: IsoConfig,
  gx: number,
  gy: number,
  gz = 0
): { x: number; y: number } {
  if (cfg.mode === "topdown") {
    return {
      x: cfg.originX + gx * cfg.topScale,
      y: cfg.originY + gy * cfg.topScale,
    };
  }
  return {
    x: cfg.originX + (gy - gx) * cfg.isoScaleX,
    y: cfg.originY + (gx + gy) * cfg.isoScaleY - gz * cfg.isoScaleZ,
  };
}

/** Invert 2D SVG coordinates on the floor plane (gz = 0) back into grid (gx, gy). */
export function unprojectPoint(
  cfg: IsoConfig,
  sx: number,
  sy: number
): { gx: number; gy: number } {
  if (cfg.mode === "topdown") {
    return {
      gx: (sx - cfg.originX) / cfg.topScale,
      gy: (sy - cfg.originY) / cfg.topScale,
    };
  }
  const a = (sx - cfg.originX) / cfg.isoScaleX;
  const b = (sy - cfg.originY) / cfg.isoScaleY;
  return {
    gx: (b - a) / 2,
    gy: (a + b) / 2,
  };
}

/** Project a circle of grid radius R lying flat on the floor into screen ellipse radii. */
export function projectFloorCircleRadii(
  cfg: IsoConfig,
  radius: number
): { rx: number; ry: number } {
  if (cfg.mode === "topdown") {
    const r = radius * cfg.topScale;
    return { rx: r, ry: r };
  }
  const sqrt2 = Math.SQRT2;
  return {
    rx: radius * cfg.isoScaleX * sqrt2,
    ry: radius * cfg.isoScaleY * sqrt2,
  };
}

/** Build an SVG polygon `points` string from a list of 3D hall coordinates. */
export function projectPoly(
  cfg: IsoConfig,
  pts: Array<[number, number, number?]>
): string {
  return pts
    .map(([gx, gy, gz = 0]) => {
      const p = projectPoint(cfg, gx, gy, gz);
      return `${p.x.toFixed(1)},${p.y.toFixed(1)}`;
    })
    .join(" ");
}
