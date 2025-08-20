#!/usr/bin/env bash
set -euo pipefail

echo "[prepare] Creating volume and network..."
docker volume create pgdata >/dev/null
docker network create app-net >/dev/null 2>&1 || true

echo "[prepare] Building images..."
docker compose build

echo "[prepare] Done."
