import importlib
import pkgutil
import threading
import time
from typing import Generator

from gateway import adapters


def load_adapters():
    """load and run all adapters"""
    threads = []
    for adapter in pkgutil.walk_packages(adapters.__path__, f"{adapters.__name__}."):
        module = importlib.import_module(adapter.name)

        if hasattr(module, "runner"):
            thread = threading.Thread(
                target=module.runner, name=adapter.name, daemon=True
            )
            thread.start()
            threads.append(thread)

    return threads


threads = load_adapters()

for thread in threads:
    thread.join()
