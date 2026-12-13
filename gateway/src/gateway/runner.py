import logging
import threading

from gateway.platform import Platform

logger = logging.getLogger(__name__)


def run_adapter_runner() -> list[threading.Thread]:
    threads = []
    for platform in list(Platform):
        thread = threading.Thread(
            target=platform.adapter.runner, name=platform.name, daemon=True
        )
        thread.start()
        threads.append(thread)

    return threads
