# Phase 2: passwordless web login (Jellyfin SSO plugin + Cloudflare Access OIDC)

Status 2026-12-20: PREPARED, NOT APPLIED. Blocked on (1) `bin/first-run.sh` (the plugin is installed by the admin account) and (2) Vi's own yes in this thread.

Prepared: `oidc:` block (redirect `https://jellyfin.vedassync.in/sso/OID/redirect/cloudflare`) in security/access/users.yaml; `access-sync plan` shows exactly one change, "create OIDC app vol1: jellyfin oidc".

Steps once approved (all by Claude except typed values):
1. `cd /Volumes/Expansion/security/access && /Volumes/Expansion/vault/bin/with-secrets shared/cloudflare-access -- node bin/access-sync.mjs apply --only jellyfin`
2. Issuer URL + client id: `... -- node bin/oidc-info.mjs jellyfin`; client secret copied by Vi from Zero Trust into the vault (`vault/bin/secret put apps/jellyfin OIDC_CLIENT_SECRET`).
3. Install plugin "SSO Authentication" (9p4/jellyfin-plugin-sso, pinned release, community made) via Dashboard > Plugins as vi-admin, restart Jellyfin, add provider `cloudflare` (issuer, client id/secret, new users get library access, admin role only for Vi's email).
4. Check the plugin's login button works at https://jellyfin.vedassync.in; keep vi-admin as break-glass. LAN/TV keep using Quick Connect.
Remove later: uninstall plugin in the dashboard; nothing else changes.
