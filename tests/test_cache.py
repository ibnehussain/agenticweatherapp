from services.cache import TTLCache


def test_cache_returns_stored_value():
    cache = TTLCache(ttl_seconds=60)

    cache.set(("paris", "celsius"), {"temperature": 21})

    assert cache.get(("paris", "celsius")) == {"temperature": 21}


def test_cache_returns_none_for_missing_key():
    assert TTLCache().get("missing") is None


def test_cache_expires_entries_after_ttl(monkeypatch):
    now = [1000.0]
    monkeypatch.setattr("services.cache.time.time", lambda: now[0])
    cache = TTLCache(ttl_seconds=300)

    cache.set("london", "cached")
    now[0] += 299
    assert cache.get("london") == "cached"

    now[0] += 2
    assert cache.get("london") is None
    assert "london" not in cache._store


def test_cache_keys_are_independent_per_unit():
    cache = TTLCache()

    cache.set(("oslo", "celsius"), "metric")
    cache.set(("oslo", "fahrenheit"), "imperial")

    assert cache.get(("oslo", "celsius")) == "metric"
    assert cache.get(("oslo", "fahrenheit")) == "imperial"
