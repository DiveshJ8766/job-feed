from jobfeed.feed import search, fresher_feed, load

JOBS = [
    {"id": "1", "company": "Acme", "title": "Data Analyst", "city": "PUNE", "experience": "0-2 yrs", "posted_on": "2026-11-02", "url": "https://x/1"},
    {"id": "2", "company": "Acme", "title": "Data Analyst", "city": "Pune", "experience": "1-3 years", "posted_on": "2026-11-05", "url": "https://x/2"},
    {"id": "3", "company": "Acme", "title": "Senior Analyst", "city": "pune", "experience": "5+ years", "posted_on": "2026-11-09", "url": "https://x/3"},
    {"id": "4", "company": "Kite", "title": "Sales Executive", "city": "bangalore", "experience": "Fresher", "posted_on": "2026-11-01", "url": "https://x/4?utm_source=feed"},
    {"id": "5", "company": "Kite", "title": "SALES EXECUTIVE", "city": "Bengaluru", "experience": "Fresher", "posted_on": "2026-11-01", "url": "https://x/4"},
]


def test_search_city_and_role_newest_first():
    assert [j["id"] for j in search(JOBS, city="pune", role_contains="ANALYST")] == ["2", "1"]


def test_search_fresher_only_false_includes_senior_posts():
    assert [j["id"] for j in search(JOBS, city="Pune", role_contains="analyst", fresher_only=False)] == ["3", "2", "1"]


def test_search_city_alias_and_dedupe():
    res = search(JOBS, city="Bangalore")
    assert len(res) == 1 and res[0]["city"] == "Bengaluru"


def test_search_no_filters_is_the_fresher_feed():
    assert search(JOBS) == fresher_feed(JOBS)


def test_real_data_counts():
    jobs = load()
    assert len(fresher_feed(jobs)) == 206  # 325 posts -> 300 after 25 tracking-URL duplicates -> 206 fresher
