# jellyfin

Self-hosted media server (movies, shows, music) for a home server: Jellyfin 10.11 in Docker Compose, with a small nginx "gate" in front.

- **Home / TV / phone:** `http://<server-lan-ip>:8329` (full access, including playback)
- **Away:** the same port over Tailscale
- **Web UI only, behind a login:** `https://jellyfin.<your-domain>` through a Cloudflare tunnel + Cloudflare Access. The gate on port 8328 **refuses video/audio file requests**, because Cloudflare's free-plan terms do not allow streaming media through its proxy.

Media is mounted read-only. Direct play is the plan; there is no hardware transcoding inside a Linux VM on macOS.

See `docs/Jellyfin-Plan.pdf` (design and reasons), `docs/Jellyfin-Guide.pdf` (use) and `docs/SETUP.md` (install on a new machine).

## Layout
| Path | What |
|------|------|
| `compose.yaml` | jellyfin + `gate-web` (8328, tunnel) + `gate-full` (8329, profile `lan`) |
| `gate/web.conf`, `gate/full.conf` | nginx configs; web.conf blocks `/Videos/`, `/Audio/`, downloads |
| `bin/first-run.sh`, `bin/first-run.py` | one-time wizard completion, libraries, Quick Connect, transcode limits |
| `config/`, `cache/` | runtime data (git-ignored) |
