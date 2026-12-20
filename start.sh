#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=== Shaadi Seating Solver ==="
echo "Building frontend bundle..."
(cd "$ROOT_DIR/frontend" && npm run build)

echo "Starting local server at http://127.0.0.1:8000 ..."
cd "$ROOT_DIR"
PYTHONPATH="$ROOT_DIR/backend" "$ROOT_DIR/backend/.venv/bin/uvicorn" app.main:app --host 127.0.0.1 --port 8000
