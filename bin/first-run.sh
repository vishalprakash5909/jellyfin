#!/bin/bash
# One-time Jellyfin setup, run by Vi in a terminal (interactive, you type the break-glass admin password once, hidden).
#   /Volumes/Expansion/apps/8328-jellyfin/bin/first-run.sh
# 1) stores the password in the vault (apps/jellyfin ADMIN_PASSWORD), 2) finishes the first-run wizard, makes the Movies/Shows/Music
# libraries, turns Quick Connect on, sets transcoding limits, 3) then starts the LAN/Tailscale door (port 8329).
# The password is never printed or written to a file. Safe to re-run: it skips a finished wizard.
set -euo pipefail
APP="$(cd "$(dirname "$0")/.." && pwd)"
VAULT=/Volumes/Expansion/vault/bin
cd "$APP"
docker compose up -d
echo "Waiting for Jellyfin..."; for i in $(seq 1 30); do curl -fsS -m3 http://127.0.0.1:8328/health >/dev/null 2>&1 && break; sleep 3; done
if ! "$VAULT/secret" fields apps/jellyfin 2>/dev/null | grep -qx ADMIN_PASSWORD; then
  echo "Type the break-glass admin password for Jellyfin (hidden; long and random is best, you will rarely need it):"
  "$VAULT/secret" put apps/jellyfin ADMIN_PASSWORD
fi
"$VAULT/with-secrets" apps/jellyfin -- python3 "$APP/bin/first-run.py"
docker compose --profile lan up -d
echo; echo "Done. TV address: http://192.168.68.60:8329   Tailscale: http://vol1-home.tail3fa118.ts.net:8329"
