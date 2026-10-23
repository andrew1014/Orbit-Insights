#!/usr/bin/env python
"""List recent MailerLite campaigns (classic v2 + new v3 fallback)."""
import json
import os
import urllib.request

KEY = os.environ.get("MAILERLITE_API_KEY", "")
if not KEY:
    # try .env files
    for p in [r"C:\Users\avega.VEGANATOR\AppData\Local\hermes\profiles\orbit\.env"]:
        if os.path.exists(p):
            for line in open(p, encoding="utf-8", errors="replace"):
                if line.startswith("MAILERLITE_API_KEY"):
                    KEY = line.split("=", 1)[1].strip().strip('"').strip("'")

print("key_present:", bool(KEY), "len:", len(KEY))

for label, url in [
    ("v3", "https://connect.mailerlite.com/api/campaigns?limit=10"),
    ("v2", "https://api.mailerlite.com/api/v2/campaigns?limit=10"),
]:
    try:
        req = urllib.request.Request(url, headers={"Authorization": "Bearer " + KEY,
                                                   "X-MailerLite-ApiKey": KEY,
                                                   "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=30) as r:
            d = json.loads(r.read().decode())
        print("=== %s ok ===" % label)
        data = d.get("data") if isinstance(d, dict) else d
        if isinstance(data, dict):
            data = data.get("data", [])
        for c in (data or []):
            print(c.get("id"), "|", c.get("name"), "|", c.get("status"), "|", c.get("date_created") or c.get("created"))
    except Exception as e:
        print("=== %s FAIL: %s" % (label, e))