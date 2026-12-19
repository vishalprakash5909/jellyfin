# Setup on a new machine

1. Docker (OrbStack or Docker Engine) and Compose v2. Copy `.env.example` to `.env`, set `VOL1` to the data drive path.
2. Media folders on the drive: `media/library/movies`, `media/library/tv`, `media/library/music`, plus `media/transcodes`.
3. Create `config/` and `cache/` (empty). In `compose.yaml` the `user:` must own the media files (here `501:20`).
4. `docker compose up -d` (Jellyfin + tunnel door on 127.0.0.1:8328), then `bin/first-run.sh` once: stores the admin password in your secret store, finishes the wizard, creates libraries, turns on Quick Connect, starts the LAN door on 8329.
5. Cloudflare: Access app for `jellyfin.<domain>` first, then the tunnel route to `http://host.docker.internal:8328`. Never route it without Access.
6. Tailscale: forward TCP 8329 to the host. TV: install the Jellyfin app, server `http://<lan-ip>:8329`, sign in with Quick Connect.
7. `first-run.sh` expects the vault CLI of the home server (`vault/bin/secret`, `with-secrets`); on another setup export `ADMIN_PASSWORD` and run `bin/first-run.py` by hand.
