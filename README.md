# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.

- Tests: `pip install pytest && pytest -q` (all pass; see `NOTES.md` for what was fixed).
- Search: `from jobfeed.feed import load, search; search(load(), city="Pune", role_contains="analyst")`.
- Frontend: `python scripts/build_site.py` writes `docs/jobs.json`; `docs/index.html` is the mobile-first page.
  Preview locally with `python -m http.server -d docs 8000`. Deployed with GitHub Pages from the `docs/` folder.
