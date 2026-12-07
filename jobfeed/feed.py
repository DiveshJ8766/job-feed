"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

# Keys are lower-case so lookups ignore the case of the input.
CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

TRACKING_PARAMS = {"fbclid", "gclid"}


def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    c = " ".join((city or "").split())
    return CITY_ALIASES.get(c.lower(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = (experience or "").lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience"))
    return y is not None and y <= 1


def canonical_url(url):
    """Lower-case scheme/host, drop utm_* and other tracking params, the fragment and a trailing slash."""
    if not url:
        return ""
    p = urlsplit(url.strip())
    query = [(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True)
             if not k.lower().startswith("utm_") and k.lower() not in TRACKING_PARAMS]
    return urlunsplit((p.scheme.lower(), p.netloc.lower(), p.path.rstrip("/"), urlencode(query), ""))


def _key(job):
    # The URL identifies a post. Company + title + city is only a fallback:
    # in data/jobs.json it collides for 69 genuinely different posts.
    url = canonical_url(job.get("url"))
    if url:
        return ("url", url)
    return ("ctc", (job.get("company") or "").strip().lower(),
            " ".join((job.get("title") or "").split()).lower(), normalize_city(job.get("city")))


def dedupe(jobs):
    """Remove the same post listed twice (same URL ignoring case/tracking params; else same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = _key(j)
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out


def fresher_feed(jobs):
    """Fresher posts with cleaned city names, duplicates removed, newest first."""
    feed = [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]
    return sorted(feed, key=lambda j: j.get("posted_on", ""), reverse=True)


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter by city (alias/case-insensitive) and a substring of the title. Newest first."""
    pool = fresher_feed(jobs) if fresher_only else sorted(
        (dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)),
        key=lambda j: j.get("posted_on", ""), reverse=True)
    if city and city.strip():
        want = normalize_city(city)
        pool = [j for j in pool if j["city"] == want]
    if role_contains and role_contains.strip():
        q = role_contains.strip().lower()
        pool = [j for j in pool if q in j["title"].lower()]
    return pool
