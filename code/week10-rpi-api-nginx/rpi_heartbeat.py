#!/usr/bin/env python3
"""Week 10 Starter: Raspberry Pi HTTPS Heartbeat Probe (schedule via cron)."""

import os
import sys
import urllib.request
import ssl

HEARTBEAT_URL = os.environ.get("HEARTBEAT_URL", "https://api.example.local/heartbeat")
CA_BUNDLE = os.environ.get("HEARTBEAT_CA", "/etc/nginx/certs/ca.crt")


def send_heartbeat() -> int:
    ctx = ssl.create_default_context(cafile=CA_BUNDLE) if os.path.exists(CA_BUNDLE) else ssl.create_default_context()
    req = urllib.request.Request(HEARTBEAT_URL, method="GET")
    with urllib.request.urlopen(req, timeout=5, context=ctx) as resp:
        body = resp.read().decode("utf-8", errors="ignore").strip()
        print(f"Heartbeat status={resp.status} body={body}")
        return resp.status


if __name__ == "__main__":
    try:
        code = send_heartbeat()
        sys.exit(0 if code == 200 else 1)
    except Exception as exc:
        print(f"Heartbeat failed: {exc}", file=sys.stderr)
        sys.exit(1)
