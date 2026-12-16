from typing import Literal

import httpx
import pytest
from fastapi.testclient import TestClient
from gateway.main import app
from gateway.platform import Platform
from gateway.shapes.facebook import FPost
from gateway.shapes.instagram import ImageType, IPost, UserTag
from gateway.shapes.svc import HealthResponse
from gateway.shapes.x import Media, MediaType, XPost
from pydantic import HttpUrl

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
def test_x_post_invalid(data: dict):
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
def test_facebook_post_invalid(data: dict):
    """Expects 422 for invalid or missing fields"""
    response = client.post("/post/facebook", json=data)
    assert response.status_code == 422, response.json()


@pytest.mark.parametrize("platform", ["instagram", "facebook", "x"])
def test_post_valid(
    monkeypatch: pytest.MonkeyPatch, platform: Literal["instagram", "facebook", "x"]
):
    data = {
        "instagram": IPost(
            caption="test",
            location_id="loc",
            collaborators=list("1"),
            media=[
                ImageType(
                    url=HttpUrl("http://google.com"),
                    user_tags=[UserTag(username="hi", x=0, y=0)],
                    type="IMAGE",
                    alt_text="str",
                )
            ],
        ),
        "facebook": FPost(
            message="test",
            link="http://google.com",
            place_id="place",
        ),
        "x": XPost(
            text="test",
            media=[
                Media(
                    url=HttpUrl("http://google.com"),
                    type=MediaType.Image,
                    alt_text="str",
                )
            ],
            made_with_ai=True,
            paid_partnership=True,
            allow_url=True,
        ),
    }

    def fake_get_client():
        return httpx.Client(
            transport=httpx.MockTransport(
                lambda _: httpx.Response(
                    status_code=500, json={"status": "error", "error": "Bad gateway"}
                )
            )
        )

    monkeypatch.setattr("gateway.client.get_http_client", fake_get_client)
    response = client.post(
        f"/post/{platform}", json=data[platform].model_dump(mode="json")
    )
    assert response.status_code == 500, response.json()
