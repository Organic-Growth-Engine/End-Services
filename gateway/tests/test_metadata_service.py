import asyncio
from datetime import datetime

import pytest
from fastapi.testclient import TestClient
from gateway.main import app
from gateway.metadata_service import ThinkLevel
from gateway.platform import Platform

client = TestClient(app)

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

    async def fake_gen_metadata(data, platforms: list[Platform], think_level=None):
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


@pytest.mark.parametrize("query", [ThinkLevel.LOW, ThinkLevel.MEDIUM, ThinkLevel.HIGH])
def test_metadata_think_param(query: ThinkLevel, monkeypatch: pytest.MonkeyPatch):
    """Expects think lvl getting passed to generate_metadata function"""

    async def fake_gen_metadata(**kwargs):
        return kwargs

    monkeypatch.setattr("gateway.operations.generate_metadata", fake_gen_metadata)
    response = client.post(f"/metadata/gen?think={query.value}", json={"data": VALID})
    assert response.status_code == 200, response.json()
    assert response.json()["think_level"] == query.value, response.json()


def test_gen_metadata_concurrent_ai_call(monkeypatch: pytest.MonkeyPatch):
    """Expects concurrency in ai_interact calls"""

    async def interact(*args, **kwargs):
        await asyncio.sleep(2)
        return {}

    monkeypatch.setattr("gateway.metadata_service.ai_interact", interact)
    start_time = datetime.now()
    response = client.post("/metadata/gen", json={"data": VALID})
    end_time = datetime.now()
    assert response.status_code == 200, response.json()
    assert response.json() == {p.name: {} for p in Platform}
    assert (end_time - start_time).seconds < 3


def test_metadata_ai_interact_retry(monkeypatch: pytest.MonkeyPatch):
    """Expects ai_interact to retry on fail model validation with increased thinking level"""

    class FakeOllamaClient:
        async def chat(self, **kwargs):
            return {"message": {"content": kwargs}}

    monkeypatch.setattr("gateway.metadata_service._get_client", FakeOllamaClient)
    response = client.post("/metadata/gen", json={"data": VALID})
    assert response.status_code == 500, (
        "Server accepts invalid input, expected 500 error"
    )
    assert "think_level.value='high'" in response.json()["detail"]["error"]
