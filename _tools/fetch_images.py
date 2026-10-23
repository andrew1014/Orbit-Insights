#!/usr/bin/env python
"""Download the week's post images from Wikimedia Commons into assets/images/2026-09-25/."""
import json
import os
import urllib.request

DEST = r"E:\APEX\Orbit-Insights\assets\images\2026-09-25"
os.makedirs(DEST, exist_ok=True)

UA = {"User-Agent": "OrbitInsights-Newsletter/1.0 (contact: avega087@gmail.com)"}

ITEMS = [
    {
        "file": "lightsail2-render.jpg",
        "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/60/LightSail_2.jpg/1280px-LightSail_2.jpg",
        "page": "https://commons.wikimedia.org/wiki/File:LightSail_2.jpg",
        "license": "CC BY-SA 3.0",
        "artist": "Josh Spradling / The Planetary Society",
        "caption": "Artist's rendering of LightSail 2, The Planetary Society's solar-sail CubeSat, sailing above Earth",
    },
    {
        "file": "cubeSat-deploy-iss.jpg",
        "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/cf/ISS-47_CubeSat_deployment_-_MinXSS_and_CADRE_satellites.jpg/1280px-ISS-47_CubeSat_deployment_-_MinXSS_and_CADRE_satellites.jpg",
        "page": "https://commons.wikimedia.org/wiki/File:ISS-47_CubeSat_deployment_-_MinXSS_and_CADRE_satellites.jpg",
        "license": "Public domain (NASA)",
        "artist": "NASA",
        "caption": "CubeSats flying free after release from the NanoRacks deployer outside the ISS Kibo module",
    },
    {
        "file": "ham-satellite-ops.jpg",
        "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/13/Morning_Satellite_Ops.jpg/1280px-Morning_Satellite_Ops.jpg",
        "page": "https://commons.wikimedia.org/wiki/File:Morning_Satellite_Ops.jpg",
        "license": "CC BY-SA 2.0",
        "artist": "Michael Styne",
        "caption": "Amateur radio operators scanning the horizon for a satellite pass during a morning operating session",
    },
    {
        "file": "alpha-centauri-concept.jpg",
        "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/90/Alpha_Centauri_A_and_Planet_%28Artist%E2%80%99s_Concept%29_%28weic2515a%29.jpg/1280px-Alpha_Centauri_A_and_Planet_%28Artist%E2%80%99s_Concept%29_%28weic2515a%29.jpg",
        "page": "https://commons.wikimedia.org/wiki/File:Alpha_Centauri_A_and_Planet_(Artist%E2%80%99s_Concept)_(weic2515a).jpg",
        "license": "CC BY 4.0",
        "artist": "NASA, ESA, CSA, STScI, R. Hurt (Caltech/IPAC)",
        "caption": "Artist's concept of a gas giant orbiting Alpha Centauri A, the nearest star system to Earth",
    },
]

credits = []
for it in ITEMS:
    path = os.path.join(DEST, it["file"])
    try:
        req = urllib.request.Request(it["url"], headers=UA)
        with urllib.request.urlopen(req, timeout=90) as r:
            data = r.read()
        with open(path, "wb") as f:
            f.write(data)
        it["bytes"] = len(data)
        print("OK  %-28s %8d bytes" % (it["file"], len(data)))
        credits.append({k: it[k] for k in ("url", "page", "license", "artist", "file", "caption", "bytes")})
    except Exception as e:
        print("FAIL %-28s %s" % (it["file"], e))

with open(os.path.join(DEST, "CREDITS.json"), "w", encoding="utf-8") as f:
    json.dump(credits, f, indent=2, ensure_ascii=False)
print("wrote CREDITS.json with", len(credits), "entries")