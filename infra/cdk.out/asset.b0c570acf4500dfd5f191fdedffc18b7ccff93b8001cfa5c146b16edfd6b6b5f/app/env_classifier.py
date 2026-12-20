from __future__ import annotations

import math
from typing import Optional

import numpy as np

from .models import ClassifiedTable, EnvZone, Opening, TableConfig, ThermalField, VenueConfig


def _clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def opening_segment(
    opening: Opening, width: float, height: float
) -> tuple[tuple[float, float], tuple[float, float]]:
    """Return the 2D endpoints ((x1, y1), (x2, y2)) of a perimeter opening."""
    if opening.wall == "north":
        x1 = _clamp(opening.offset, 0.0, width)
        x2 = _clamp(opening.offset + opening.length, 0.0, width)
        return (x1, 0.0), (x2, 0.0)
    if opening.wall == "south":
        x1 = _clamp(opening.offset, 0.0, width)
        x2 = _clamp(opening.offset + opening.length, 0.0, width)
        return (x1, height), (x2, height)
    if opening.wall == "west":
        y1 = _clamp(opening.offset, 0.0, height)
        y2 = _clamp(opening.offset + opening.length, 0.0, height)
        return (0.0, y1), (0.0, y2)
    # east
    y1 = _clamp(opening.offset, 0.0, height)
    y2 = _clamp(opening.offset + opening.length, 0.0, height)
    return (width, y1), (width, y2)


def point_to_segment_distance(
    px: float,
    py: float,
    a: tuple[float, float],
    b: tuple[float, float],
) -> float:
    """Compute Euclidean distance from point (px, py) to segment a-b."""
    ax, ay = a
    bx, by = b
    dx = bx - ax
    dy = by - ay
    len_sq = dx * dx + dy * dy
    if len_sq == 0.0:
        return math.hypot(px - ax, py - ay)
    t = _clamp(((px - ax) * dx + (py - ay) * dy) / len_sq, 0.0, 1.0)
    proj_x = ax + t * dx
    proj_y = ay + t * dy
    return math.hypot(px - proj_x, py - proj_y)


def _solve_2d_heat_pde(venue: VenueConfig) -> tuple[ThermalField, np.ndarray]:
    """Solve steady-state 2D screened heat-diffusion & convective infiltration PDE.

    PDE over venue floor [0, W] x [0, H] with insulated solid-wall Neumann BCs:
        (-D * Laplacian + alpha_hvac + sum_k beta_k(x,y)) T(x,y)
            = alpha_hvac * T_indoor + (sum_k beta_k(x,y)) * T_exterior + sum_m Q_m(x,y)

    Solved via matrix-free Jacobi-preconditioned Conjugate Gradient in pure NumPy.
    """
    W = max(venue.width, 4.0)
    H = max(venue.height, 4.0)
    nx = 45
    ny = 31

    xs = np.linspace(0.0, W, nx)
    ys = np.linspace(0.0, H, ny)
    dx = float(xs[1] - xs[0])
    dy = float(ys[1] - ys[0])

    thresholds = venue.thresholds
    t_ext = float(thresholds.exterior_temp_c)
    t_ind = float(thresholds.indoor_target_c)

    # Penetration length lambda scales with draught_distance; air-exchange diffusivity D = lambda^2 * alpha
    lam = max(0.85, 0.85 * float(thresholds.draught_distance))
    alpha = 1.0
    D = lam * lam * alpha

    X, Y = np.meshgrid(xs, ys, indexing="xy")  # shape (ny, nx)
    beta = np.zeros((ny, nx), dtype=np.float64)

    # Subtle ambient perimeter wall envelope loss when exterior openings exist
    beta_wall = 0.025 if venue.openings else 0.0
    beta[:, 0] += beta_wall
    beta[:, -1] += beta_wall
    beta[0, :] += beta_wall
    beta[-1, :] += beta_wall

    # Convective winter air infiltration plumes along windows and entrances
    sigma_in = 0.28 + 0.16 * float(thresholds.draught_distance)
    for opening in venue.openings:
        is_entrance = opening.kind == "entrance"
        gain = 5.4 if is_entrance else 3.7
        seg_sigma = (sigma_in * 2.4 + 0.55) if is_entrance else sigma_in
        perp_sigma = (sigma_in * 3.8 + 0.9) if is_entrance else sigma_in
        off = float(opening.offset)
        length = float(opening.length)
        if opening.wall == "north":
            seg_dist = np.maximum(0.0, np.where(X < off, off - X, np.where(X > off + length, X - (off + length), 0.0)))
            perp_dist = Y
        elif opening.wall == "south":
            seg_dist = np.maximum(0.0, np.where(X < off, off - X, np.where(X > off + length, X - (off + length), 0.0)))
            perp_dist = H - Y
        elif opening.wall == "west":
            seg_dist = np.maximum(0.0, np.where(Y < off, off - Y, np.where(Y > off + length, Y - (off + length), 0.0)))
            perp_dist = X
        else:  # east
            seg_dist = np.maximum(0.0, np.where(Y < off, off - Y, np.where(Y > off + length, Y - (off + length), 0.0)))
            perp_dist = W - X
        plume_r2 = (seg_dist / seg_sigma) ** 2 + (perp_dist / perp_sigma) ** 2
        beta += gain * np.exp(-0.5 * plume_r2)

    # Warm hearth / brass brazier sources inside the venue
    heater_q = np.zeros((ny, nx), dtype=np.float64)
    for heater in venue.heaters:
        r2 = (X - float(heater.x)) ** 2 + (Y - float(heater.y)) ** 2
        heater_q += float(heater.power) * np.exp(-0.5 * r2 / (1.85 ** 2))

    inv_dx2 = D / (dx * dx)
    inv_dy2 = D / (dy * dy)

    diag = alpha + beta + 2.0 * inv_dx2 + 2.0 * inv_dy2
    # Homogeneous Neumann boundary adjustment on perimeter nodes
    diag[:, 0] -= inv_dx2
    diag[:, -1] -= inv_dx2
    diag[0, :] -= inv_dy2
    diag[-1, :] -= inv_dy2

    b = alpha * t_ind + beta * t_ext + heater_q

    def apply_operator(u: np.ndarray) -> np.ndarray:
        out = diag * u
        out[:, 1:] -= inv_dx2 * u[:, :-1]
        out[:, :-1] -= inv_dx2 * u[:, 1:]
        out[1:, :] -= inv_dy2 * u[:-1, :]
        out[:-1, :] -= inv_dy2 * u[1:, :]
        return out

    T = b / diag
    r = b - apply_operator(T)
    inv_diag = 1.0 / diag
    z = inv_diag * r
    p = z.copy()
    rz = float(np.sum(r * z))

    for _ in range(200):
        if math.sqrt(float(np.mean(r * r))) < 1e-6:
            break
        Ap = apply_operator(p)
        denom = float(np.sum(p * Ap))
        if denom <= 1e-18:
            break
        alpha_cg = rz / denom
        T = T + alpha_cg * p
        r = r - alpha_cg * Ap
        z = inv_diag * r
        rz_new = float(np.sum(r * z))
        p = z + (rz_new / max(rz, 1e-18)) * p
        rz = rz_new

    rounded_grid = [[round(float(val), 2) for val in row] for row in T]
    field = ThermalField(
        nx=nx,
        ny=ny,
        min_temp_c=round(float(T.min()), 2),
        max_temp_c=round(float(T.max()), 2),
        grid=rounded_grid,
    )
    return field, T


def _bilinear_sample(T: np.ndarray, px: float, py: float, width: float, height: float) -> float:
    ny, nx = T.shape
    dx = max(width, 4.0) / (nx - 1)
    dy = max(height, 4.0) / (ny - 1)
    fx = _clamp(px, 0.0, width) / dx
    fy = _clamp(py, 0.0, height) / dy
    ix = min(nx - 2, max(0, int(fx)))
    iy = min(ny - 2, max(0, int(fy)))
    ux = fx - ix
    uy = fy - iy
    return float(
        (1.0 - ux) * (1.0 - uy) * T[iy, ix]
        + ux * (1.0 - uy) * T[iy, ix + 1]
        + (1.0 - ux) * uy * T[iy + 1, ix]
        + ux * uy * T[iy + 1, ix + 1]
    )


def _sample_table_temperature(table: TableConfig, venue: VenueConfig, T: np.ndarray) -> float:
    """Sample steady-state floor temperature across center and opening-exposed table rim."""
    pts = [(table.x, table.y)]
    r = max(venue.table_radius, 0.2)
    for k in range(8):
        angle = (2.0 * math.pi * k) / 8.0
        pts.append(
            (
                _clamp(table.x + r * math.cos(angle), 0.0, venue.width),
                _clamp(table.y + r * math.sin(angle), 0.0, venue.height),
            )
        )
    sampled = [_bilinear_sample(T, px, py, venue.width, venue.height) for px, py in pts]
    center_temp = sampled[0]
    rim_min_temp = min(sampled[1:])
    return round(0.45 * center_temp + 0.55 * rim_min_temp, 2)


def _classify_from_field(
    table: TableConfig, venue: VenueConfig, T: np.ndarray
) -> ClassifiedTable:
    nearest_dist: Optional[float] = None
    nearest_opening: Optional[Opening] = None

    for opening in sorted(venue.openings, key=lambda o: o.opening_id):
        seg_a, seg_b = opening_segment(opening, venue.width, venue.height)
        center_dist = point_to_segment_distance(table.x, table.y, seg_a, seg_b)
        edge_dist = max(0.0, center_dist - venue.table_radius)
        if nearest_dist is None or edge_dist < nearest_dist:
            nearest_dist = edge_dist
            nearest_opening = opening

    temperature_c = _sample_table_temperature(table, venue, T)
    thresholds = venue.thresholds

    if not venue.openings and temperature_c > thresholds.draught_temp_c:
        auto_env: EnvZone = "warm"
    elif temperature_c <= thresholds.draught_temp_c + 1e-6:
        auto_env = "draught"
    else:
        auto_env = "warm"

    effective_env: EnvZone = table.env_override if table.env_override is not None else auto_env

    # Continuous effective temperature respects manual zone overrides when toggled
    if table.env_override == "warm":
        effective_temp_c = round(max(temperature_c, thresholds.indoor_target_c), 2)
    elif table.env_override == "draught":
        effective_temp_c = round(min(temperature_c, thresholds.draught_temp_c - 0.8), 2)
    else:
        effective_temp_c = temperature_c

    temp_floor = thresholds.draught_temp_c - 6.0
    hearth_headroom = 2.5 if venue.heaters else 0.0
    temp_ceil = max(thresholds.indoor_target_c + hearth_headroom, thresholds.draught_temp_c + 1.5)
    thermal_comfort = round(
        _clamp((effective_temp_c - temp_floor) / max(temp_ceil - temp_floor, 0.5), 0.0, 1.0),
        4,
    )

    return ClassifiedTable(
        **table.model_dump(),
        auto_env=auto_env,
        effective_env=effective_env,
        temperature_c=temperature_c,
        effective_temp_c=effective_temp_c,
        thermal_comfort=thermal_comfort,
        nearest_opening_distance=round(nearest_dist, 2) if nearest_dist is not None else None,
        nearest_opening_id=nearest_opening.opening_id if nearest_opening is not None else None,
        nearest_opening_label=nearest_opening.label if nearest_opening is not None else None,
    )


def compute_venue_thermodynamics(venue: VenueConfig) -> tuple[list[ClassifiedTable], ThermalField]:
    """Solve 2D thermal diffusion field and classify all venue tables deterministically."""
    field, T = _solve_2d_heat_pde(venue)
    ordered = sorted(venue.tables, key=lambda t: (t.table_number, t.table_id))
    classified = [_classify_from_field(t, venue, T) for t in ordered]
    return classified, field


def classify_table(table: TableConfig, venue: VenueConfig) -> ClassifiedTable:
    """Classify a single table using the venue's solved 2D thermal field."""
    _, T = _solve_2d_heat_pde(venue)
    return _classify_from_field(table, venue, T)


def classify_venue_tables(venue: VenueConfig) -> list[ClassifiedTable]:
    """Classify all tables in the venue deterministically sorted by table_number."""
    classified, _ = compute_venue_thermodynamics(venue)
    return classified
