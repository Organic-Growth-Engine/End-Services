from collections.abc import Iterator
from subprocess import Popen

import pytest
from gateway.platform import Platform


@pytest.fixture(scope="session")
def procs() -> Iterator[list[Popen]]:
    proc_list = [x.adapter.runner() for x in list(Platform)]
    yield proc_list
    for p in proc_list:
        p.terminate()
        p.wait(timeout=5)
