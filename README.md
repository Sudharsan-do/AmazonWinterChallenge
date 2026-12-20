# Shaadi Seating Solver — Interactive Winter Wedding Seating Planner

An end-to-end constraint-optimised seating planner and interactive 2D architectural diorama for an Indian winter wedding reception (~400 guests across 20 grand round banquet tables).

## Key Capabilities

- **Interactive 2D Winter Wedding Diorama (`frontend/src/components/diorama/`)**:
  - Winter evening snowy exterior with glowing garden lanterns, warm doorway light spill, snowfall, and arriving guests along the path.
  - Warm ivory & maroon royal wedding hall with Mandap stage, flickering brass diyas, marigold motifs, rangoli foyer, windows, entrances, and animated airflow ribbons.
  - Distinct visual environmental zones: **Warm** (golden light pool), **Cold** (cool slate halo), and **Draught** (frost blue aura & wind streams).
  - 20 spacious 2D round banquet tables showing individual thalis, cushioned chairs, 2-seat wheelchair accessible bays, seat-unit occupancy (`seats/capacity`), relationship constellation threads, and real-time animated walking transitions when guests move or arrive.
  - Supports reduced motion (`prefers-reduced-motion` and an interactive toggle).
- **Constraint Optimisation Engine (`backend/app/solver.py`)**:
  - Powered by **Google OR-Tools CP-SAT** with deterministic execution (`num_search_workers = 1`, fixed seed) and smart constraint-aware warm-start hinting.
  - Strictly enforces **Hard Constraints (H1–H7)**: table capacities (**wheelchair users consume 2 seats each**), full confirmed guest seating, no duplicates, separation (`must_not_sit_with`), mandatory companions (`must_sit_with`), wheelchair space limits, and draught-free restrictions, reporting exact infeasibility diagnostics whenever constraints conflict.
  - Optimises **Soft Constraints (S1–S4)**: family group cohesion, friend group cohesion, warmth preferences (`none` / `normal` / `strong`), and seating stability during re-optimisation.
  - Diagnoses and explains exact conflicting hard constraints whenever a configuration is infeasible (never silently violates hard constraints).
- **Proximity Environmental Classification (`backend/app/env_classifier.py`)**:
  - Classifies each table from edge clearance to the nearest window or entrance using configurable thresholds (default: `<= 1.0` unit = Draught, `<= 3.0` units = Cold, `> 3.0` units = Warm), with per-table manual overrides.
- **Late RSVP & Cancellation Handling (`backend/app/main.py`)**:
  - Generates a reviewable `ProposalDiff` (`+Added`, `Moved`, `Removed`, `Preserved`) without modifying the approved plan until explicitly approved.
- **Guest Import/Export & Local Persistence (`backend/app/csv_io.py`, `backend/app/persistence.py`)**:
  - Downloadable CSV template, CSV & Excel (`.xlsx`) import with row-by-row validation errors, and local SQLite persistence (`data/shaadi_solver.db`).

## Quick Start (Local)

### Prerequisites
- Python 3.11+
- Node.js 20+ / npm

### 1. Install Dependencies (if not already installed)
```bash
python3 -m venv backend/.venv
backend/.venv/bin/pip install -r backend/requirements.txt
cd frontend && npm install
```

### 2. Run Locally (Single Command)
```bash
chmod +x start.sh
./start.sh
```
Then open `http://127.0.0.1:8000` in your browser.

### Development Mode (Hot Reload)
Terminal 1 (Backend API):
```bash
PYTHONPATH=backend backend/.venv/bin/uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```
Terminal 2 (Vite Frontend):
```bash
cd frontend && npm run dev
```
Open `http://127.0.0.1:5173`.

## Running Tests

```bash
cd backend
.venv/bin/pytest -v
```
Tests cover all 10 required solver & validation cases (`test_solver.py`), proximity classification (`test_env_classifier.py`), CSV/Excel validation (`test_csv_io.py`), SQLite persistence (`test_persistence.py`), and end-to-end API flows (`test_api_e2e.py`).
