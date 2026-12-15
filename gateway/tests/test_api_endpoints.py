import pytest
from fastapi.testclient import TestClient
from gateway.main import app
from gateway.platform import Platform
from gateway.shapes.svc import HealthResponse

client = TestClient(app)


@pytest.mark.parametrize(
    "method, path",
    [
        ("GET", "/platform"),
        ("GET", "/health/test"),
        ("POST", "/metadata/gen"),
        ("POST", "/post/instagram"),
        ("POST", "/post/facebook"),
        ("POST", "/post/x"),
    ],
)
def test_check_all_endpoints(method: str, path: str):
    """Expects all endpoint is registered"""
    response = client.request(method, path)
    assert response.status_code not in (404, 405)


def test_platform_health_endpoint():
    """Expects health response of all the platform"""
    for platform in Platform:
        res_platforms = client.get(f"/health/{platform.value}").json()
        assert HealthResponse.model_validate(res_platforms)


def test_platform_endpoint():
    """Expects list of platform"""
    res_platforms = client.get("/platform").json()
    assert isinstance(res_platforms, list)
    platforms = {x.value.capitalize() for x in Platform}
    assert platforms == set(res_platforms)


VALID = {
    "title": "title",
    "description": "desc",
    "media_type": "image",
    "media_url": "https://example.com",
}


@pytest.mark.parametrize(
    "data",
    [
        {},
        {"data": {}},
        {"data": {**VALID, "media_type": "smth"}},
        {"data": {**VALID, "media_type": "image", "media_url": "xyz://xyz/test"}},
        {"data": {**VALID, "media_type": "image", "media_url": "xyz"}},
        {"data": {**VALID, "title": ""}},
        {"data": {**VALID, "description": ""}},
        {"data": {**VALID, "title": "", "description": ""}},
    ],
)
def test_metadata_gen_invalid_input_endpoint(data: dict):
    """Expects invalid fields"""
    resp = client.post("/metadata/gen", json=data)
    assert resp.status_code == 422, resp.json()


@pytest.mark.parametrize(
    "data",
    [
        {"data": {**VALID}},
        {"data": {**VALID, "media_type": "video"}},
        {"data": {**VALID}, "platforms": ["instagram"]},
        {"data": {**VALID}, "platforms": ["x"]},
        {"data": {**VALID}, "platforms": ["facebook"]},
        {"data": {**VALID}, "platforms": ["instagram", "facebook"]},
        {"data": {**VALID}, "platforms": ["instagram", "facebook", "x"]},
    ],
)
def test_metadata_gen_input_endpoint(data: dict, monkeypatch):
    """Expects result corresponding to platform"""

    async def fake_gen_metadata(data, platforms: list[Platform]):
        # Note: setting empty dict for test bcz no point type testing of mockdata
        return {p.value.capitalize(): {} for p in platforms}

    monkeypatch.setattr("gateway.operations.generate_metadata", fake_gen_metadata)
    resp = client.post("/metadata/gen", json=data)
    assert resp.status_code == 200, resp.json()
    if not data.get("platforms"):
        assert resp.json() == {p.value.capitalize(): {} for p in Platform}
    else:
        assert resp.json() == {
            p.value.capitalize(): {}
            for p in Platform
            if p.value in data.get("platforms", [])
        }, resp.json()


@pytest.mark.parametrize(
    "data",
    [
        {},
        {"data": {}},
        {"data": {"caption": ""}},
    ],
)
def test_insta_post_invalid(data: dict):
    """Expects 422 for invalid or missing fields"""
    response = client.post("/post/instagram", json=data)
    assert response.status_code == 422, response.json()


@pytest.mark.parametrize(
    "data",
    [
        {},
        {"data": {}},
        {"data": {"caption": ""}},
    ],
)
def text_x_post_invalid(data: dict):
    """Expects 422 for invalid or missing fields"""
    response = client.post("/post/x", json=data)
    assert response.status_code == 422, response.json()


@pytest.mark.parametrize(
    "data",
    [
        {},
        {"data": {}},
        {"data": {"caption": ""}},
    ],
)
def text_facebook_post_invalid(data: dict):
    """Expects 422 for invalid or missing fields"""
    response = client.post("/post/facebook", json=data)
    assert response.status_code == 422, response.json()


def test_insta_post_valid(): ...
