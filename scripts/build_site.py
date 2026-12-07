"""Write docs/jobs.json (the cleaned fresher feed) for the static page in docs/.

Run from the repo root:  python scripts/build_site.py
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from jobfeed.feed import load, fresher_feed  # noqa: E402

FIELDS = ("id", "title", "company", "city", "experience", "posted_on", "url")


def main():
    feed = fresher_feed(load(os.path.join(ROOT, "data", "jobs.json")))
    rows = [{k: j[k] for k in FIELDS} for j in feed]
    out = os.path.join(ROOT, "docs", "jobs.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, separators=(",", ":"))
    print(f"wrote {len(rows)} fresher posts to {os.path.relpath(out, ROOT)}")


if __name__ == "__main__":
    main()
