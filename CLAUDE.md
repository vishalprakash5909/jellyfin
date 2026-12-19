# Claude notes: jellyfin (ports 8328 tunnel door, 8329 LAN/tailnet door)

Read /Volumes/Expansion/claude/memory/apps/8328-jellyfin/MEMORY.md first. Rules:
- Never print or write the admin password. It lives in the vault (`apps/jellyfin` ADMIN_PASSWORD); Vi types it via `bin/first-run.sh`.
- Do not route video/audio through `jellyfin.vedassync.in` (Cloudflare free-plan terms). Keep the `/Videos/` and `/Audio/` block in `gate/web.conf`.
- Media mounts stay `:ro`. Config and cache live on the drive, never committed.
- Pinned image `jellyfin/jellyfin:10.11.11`; bump deliberately and note it in the CHANGELOG.
- Do not run `bin/first-run.py` outside `first-run.sh` against the real server (it would set an unknown password); test only against a throwaway container with `JF_BASE`.
- Update `docs/Jellyfin-Plan.html|pdf` and `docs/Jellyfin-Guide.html|pdf` (Chrome headless print) when behaviour changes.
