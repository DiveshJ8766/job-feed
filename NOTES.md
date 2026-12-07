# NOTES

1. **Broke:** `min_years` took the last number ("0-2 yrs" → 2, "1-3 years" → 3), so ~60 fresher posts vanished. Now it takes the smallest.
2. **Broke:** `CITY_ALIASES` was looked up with the raw string, so "Bangalore"/"PUNE" missed. Lookup is now lower-case and whitespace-collapsed.
3. **Broke:** `dedupe` compared raw company/title/city, and `fresher_feed` deduped before cleaning the city, so case variants slipped through.
4. **Changed:** a post is now identified by its URL with `utm_*`/`gclid`/`fbclid` stripped; company + title + city is only the fallback when there is no URL.
5. **Why:** in `jobs.json` the old key merges 69 genuinely different posts (same company/title/city, different experience and date). The real duplicates are the 25 `?utm_source=feed` copies: 325 → 300 → 206 fresher posts.
6. **Added:** `search(jobs, city=None, role_contains=None, fresher_only=True)`, newest first, plus `tests/test_search.py` (the three original tests are untouched).
7. **Frontend:** `docs/index.html`, a static mobile-first page (city chips, search box, `?city=&q=` in the URL) reading `docs/jobs.json` from `scripts/build_site.py`.
8. **Threw away:** a framework/build step (plain HTML+JS is enough for 206 rows) and filtering by title. 17 "Senior Software Engineer" posts say "Fresher"/"0-1 years"; I trust the experience field and show them.
9. **Limits:** "Navi Mumbai" → "Mumbai" kept as given, though they're different cities. No backend endpoint; search on the page runs in the browser.
