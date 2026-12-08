"""Reads both apps from Google Play and saves the result in data.json."""
import json
import sys
from pathlib import Path

from google_play_scraper import app

APPS = {"radha": "com.radhegopal.hdwallpapers", "mahadev": "com.mahadev.lordshiva"}
OUT = Path(__file__).resolve().parent.parent / "data.json"


def main():
    data = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    failed = False
    for key, package in APPS.items():
        try:
            d = app(package, lang="en", country="in")
            new = {
                "title": d.get("title"),
                "score": round(d["score"], 1) if d.get("score") else None,
                "ratings": d.get("ratings"),
                "installs": d.get("installs"),
                "updated": d.get("lastUpdatedOn"),
                "icon": d.get("icon"),
                "screenshots": (d.get("screenshots") or [])[:8],
            }
            if not new["title"] or not new["icon"]:
                raise ValueError("Play Store page could not be read properly")
            # An empty value never overwrites the last good one.
            data[key] = {**data.get(key, {}), **{k: v for k, v in new.items() if v}}
            print("OK", package)
        except Exception as error:
            failed = True
            print("FAILED", package, error)
    OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
