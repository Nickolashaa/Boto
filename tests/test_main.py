def test_shorten_returns_code(client):
    resp = client.post("/shortgen", json={"url": "https://example.com"})
    assert resp.status_code == 200
    data = resp.json()
    assert "code" in data
    assert "short_url" in data
    assert len(data["code"]) == 6


def test_shorten_same_url_returns_same_code(client):
    resp1 = client.post("/shortgen", json={"url": "https://example.com/page"})
    resp2 = client.post("/shortgen", json={"url": "https://example.com/page"})
    assert resp1.json()["code"] == resp2.json()["code"]


def test_shorten_different_urls_return_different_codes(client):
    resp1 = client.post("/shortgen", json={"url": "https://example.com/a"})
    resp2 = client.post("/shortgen", json={"url": "https://example.com/b"})
    assert resp1.json()["code"] != resp2.json()["code"]


def test_redirect_existing_code(client):
    resp = client.post("/shortgen", json={"url": "https://example.com/redirect"})
    code = resp.json()["code"]

    redirect_resp = client.get(f"/{code}", follow_redirects=False)
    assert redirect_resp.status_code == 307
    assert redirect_resp.headers["location"] == "https://example.com/redirect"


def test_redirect_nonexistent_code(client):
    resp = client.get("/nonexistent", follow_redirects=False)
    assert resp.status_code == 404


def test_shorten_invalid_url(client):
    resp = client.post("/shortgen", json={"url": "not-a-url"})
    assert resp.status_code == 422


def test_short_url_contains_base(client):
    resp = client.post("/shortgen", json={"url": "https://example.com"})
    data = resp.json()
    assert data["short_url"].startswith("http://testserver/")
    assert data["short_url"].endswith(data["code"])


def test_stats_returns_click_count(client):
    resp = client.post("/shortgen", json={"url": "https://example.com/stats"})
    code = resp.json()["code"]

    stats = client.get(f"/{code}/stats").json()
    assert stats["clicks"] == 0
    assert stats["url"] == "https://example.com/stats"
    assert stats["code"] == code
    assert "created_at" in stats


def test_stats_increments_on_redirect(client):
    resp = client.post("/shortgen", json={"url": "https://example.com/counter"})
    code = resp.json()["code"]

    client.get(f"/{code}", follow_redirects=False)
    client.get(f"/{code}", follow_redirects=False)
    client.get(f"/{code}", follow_redirects=False)

    stats = client.get(f"/{code}/stats").json()
    assert stats["clicks"] == 3


def test_stats_nonexistent_code(client):
    resp = client.get("/nocode/stats")
    assert resp.status_code == 404
