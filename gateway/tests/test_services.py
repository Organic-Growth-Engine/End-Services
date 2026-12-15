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
        ("POST", "/metadata/post"),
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
