#!/usr/bin/env bash
set -euo pipefail

echo "[stop] Stopping containers..."
docker compose stop
echo "[stop] Done. Data preserved."
