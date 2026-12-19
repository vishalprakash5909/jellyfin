#!/usr/bin/env python3
"""Finish Jellyfin's first-run wizard and baseline settings through the API (password comes from the env, set by with-secrets)."""
import json, os, sys, urllib.request, urllib.error

BASE = os.environ.get("JF_BASE", "http://127.0.0.1:8328")
ADMIN = "vi-admin"
HDR = {"Content-Type": "application/json",
       "X-Emby-Authorization": 'MediaBrowser Client="vol1-setup", Device="vol1", DeviceId="vol1-setup", Version="1.0"'}

def call(method, path, body=None, token=None):
    h = dict(HDR)
    if token:
        h["X-Emby-Authorization"] += f', Token="{token}"'
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read()
            return json.loads(raw) if raw else None
    except urllib.error.HTTPError as e:
        sys.exit(f"{method} {path} -> HTTP {e.code} {e.read()[:200]!r}")

pw = os.environ.get("ADMIN_PASSWORD")
if not pw:
    sys.exit("ADMIN_PASSWORD missing (run through bin/first-run.sh)")

info = call("GET", "/System/Info/Public")
if not info.get("StartupWizardCompleted"):
    call("POST", "/Startup/Configuration", {"UICulture": "en-US", "MetadataCountryCode": "IN", "PreferredMetadataLanguage": "en"})
    call("GET", "/Startup/User")
    call("POST", "/Startup/User", {"Name": ADMIN, "Password": pw})
    call("POST", "/Startup/RemoteAccess", {"EnableRemoteAccess": True, "EnableAutomaticPortMapping": False})
    call("POST", "/Startup/Complete")
    print("wizard finished")
else:
    print("wizard was already finished; reusing it")

auth = call("POST", "/Users/AuthenticateByName", {"Username": ADMIN, "Pw": pw})
tok = auth["AccessToken"]

cfg = call("GET", "/System/Configuration", token=tok)
cfg.update({"ServerName": "Vol1 Jellyfin", "QuickConnectAvailable": True, "EnableMetrics": False,
            "LibraryScanFanoutConcurrency": 1, "LibraryMetadataRefreshConcurrency": 1})
call("POST", "/System/Configuration", cfg, token=tok)

enc = call("GET", "/System/Configuration/encoding", token=tok)
enc.update({"TranscodingTempPath": "/transcode", "EncodingThreadCount": 2, "HardwareAccelerationType": "none",
            "EnableThrottling": True, "EnableSegmentDeletion": True})
call("POST", "/System/Configuration/encoding", enc, token=tok)

net = call("GET", "/System/Configuration/network", token=tok)
net["KnownProxies"] = ["jellyfin-gate-web", "jellyfin-gate-full"]   # so client IPs in logs are the real ones
call("POST", "/System/Configuration/network", net, token=tok)

have = {f["Name"] for f in call("GET", "/Library/VirtualFolders", token=tok)}
for name, ctype, path in (("Movies", "movies", "/media/movies"), ("Shows", "tvshows", "/media/shows"), ("Music", "music", "/media/music")):
    if name in have:
        continue
    opts = {"LibraryOptions": {"PathInfos": [{"Path": path}], "EnableRealtimeMonitor": False,
                               "SaveLocalMetadata": False, "EnablePhotos": False}}
    call("POST", f"/Library/VirtualFolders?name={name}&collectionType={ctype}&refreshLibrary=false", opts, token=tok)
    print("library", name, "->", path)
print("settings applied: Quick Connect on, 2 encoder threads, transcodes to /transcode, libraries read-only")
