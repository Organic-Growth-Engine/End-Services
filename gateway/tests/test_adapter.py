import time
from collections.abc import Iterator
from subprocess import Popen

import pytest
from gateway.platform import Platform, load_adapters
from gateway.shapes.svc import HealthResponse, Svc


def test_check_adapter_len() -> None:
    """Expects load_adapters and platform's same length"""
    assert len(load_adapters()) == len(list(Platform))


def test_load_adapters_return() -> None:
    """Expects every platforms adapters"""
    loaded_adapters = load_adapters()

    for platform in list(Platform):
        adapter = loaded_adapters.get(platform.value, None)
        assert adapter, isinstance(adapter, Svc)


# TODO: shift this to conftest.py for global access
@pytest.fixture(scope="session")
def procs() -> Iterator[list[Popen]]:
    proc_list = [x.adapter.runner() for x in list(Platform)]
    yield proc_list
    for p in proc_list:
        p.terminate()
        p.wait(timeout=5)


def test_adapter_runner(procs: list[Popen]) -> None:
    """Expects runner is online"""
    time.sleep(3)
    for proc in procs:
        assert proc.poll() is None


def test_adapter_health() -> None:
    """Expects health adapter response contain status field"""
    for platform in list(Platform):
        assert isinstance(platform.adapter.health(), HealthResponse)
        # TODO: check response both status
