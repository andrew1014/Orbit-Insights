#!/usr/bin/env python
"""Search Wikimedia Commons for candidate images via the MediaWiki API."""
import json
import urllib.parse
import urllib.request

API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "OrbitInsights-Newsletter/1.0 (contact: avega087@gmail.com)"}

QUERIES = [
    "LightSail 2 solar sail",
    "IKAROS solar sail",
    "CubeSat deployment ISS",
    "solar sail spacecraft",
    "NanoRacks CubeSat deployer",
    "solar sail concept",
    "ChipSat",
]


def search(q, limit=6):
    params = {
        "action": "query", "format": "json", "generator": "search",
        "gsrsearch": "filetype:bitmap " + q, "gsrnamespace": "6", "gsrlimit": str(limit),
        "prop": "imageinfo", "iiprop": "url|extmetadata|size",
        "iiurlwidth": "1200",
    }
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r:
        d = json.loads(r.read().decode())
    out = []
    for p in (d.get("query", {}).get("pages", {}) or {}).values():
        ii = (p.get("imageinfo") or [{}])[0]
        em = ii.get("extmetadata", {}) or {}
        out.append({
            "title": p.get("title"),
            "w": ii.get("width"), "h": ii.get("height"),
            "thumb": ii.get("thumburl"),
            "url": ii.get("url"),
            "license": (em.get("LicenseShortName") or {}).get("value"),
            "artist": (em.get("Artist") or {}).get("value", "")[:160],
            "credit": (em.get("Credit") or {}).get("value", "")[:120],
            "desc": (em.get("ImageDescription") or {}).get("value", "")[:220],
        })
    return out


for q in QUERIES:
    print("=" * 70)
    print("QUERY:", q)
    try:
        for r in search(q):
            print("- %s | %sx%s | %s" % (r["title"], r["w"], r["h"], r["license"]))
            print("   thumb: %s" % r["thumb"])
            print("   artist: %s" % r["artist"].replace("\n", " "))
            print("   desc: %s" % r["desc"].replace("\n", " "))
    except Exception as e:
        print("  FAIL:", e)