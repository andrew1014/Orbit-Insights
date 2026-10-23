#!/usr/bin/env python
"""Search Wikimedia Commons for ham-radio / ground station imagery."""
import json
import urllib.parse
import urllib.request

API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "OrbitInsights-Newsletter/1.0 (contact: avega087@gmail.com)"}


def search(q, limit=6):
    params = {
        "action": "query", "format": "json", "generator": "search",
        "gsrsearch": "filetype:bitmap " + q, "gsrnamespace": "6", "gsrlimit": str(limit),
        "prop": "imageinfo", "iiprop": "url|extmetadata|size", "iiurlwidth": "1200",
    }
    req = urllib.request.Request(API + "?" + urllib.parse.urlencode(params), headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r:
        d = json.loads(r.read().decode())
    out = []
    for p in (d.get("query", {}).get("pages", {}) or {}).values():
        ii = (p.get("imageinfo") or [{}])[0]
        em = ii.get("extmetadata", {}) or {}
        out.append((p.get("title"), ii.get("width"), ii.get("height"),
                    (em.get("LicenseShortName") or {}).get("value"),
                    ii.get("thumburl"),
                    (em.get("Artist") or {}).get("value", "")[:120].replace("\n", " "),
                    (em.get("ImageDescription") or {}).get("value", "")[:200].replace("\n", " ")))
    return out


for q in ["amateur radio satellite ground station antenna",
          "SatNOGS ground station",
          "ESP32 LoRa board",
          "ham radio antenna rooftop",
          "solar sail LightSail deployment",
          "Alpha Centauri artist impression"]:
    print("=" * 70)
    print("QUERY:", q)
    try:
        for t, w, h, lic, thumb, art, desc in search(q):
            print("- %s | %sx%s | %s" % (t, w, h, lic))
            print("   thumb: %s" % thumb)
            print("   artist: %s" % art)
            print("   desc: %s" % desc)
    except Exception as e:
        print("  FAIL:", e)