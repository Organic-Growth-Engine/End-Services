import importlib
import logging
import pkgutil
from enum import Enum

from fastapi import HTTPException
from pydantic import BaseModel

from gateway import adapters
from gateway.shapes.facebook import FPost
from gateway.shapes.instagram import IPost
from gateway.shapes.svc import Svc
from gateway.shapes.x import XPost

logger = logging.getLogger(__name__)


def load_adapters() -> dict[str, Svc]:
    registry: dict[str, Svc] = {}

    for adapter in pkgutil.walk_packages(adapters.__path__, f"{adapters.__name__}."):
        module = importlib.import_module(adapter.name)
        adapter_name = adapter.name.split(".")[-1]

        if not isinstance(module, Svc):
            logger.error(f"{adapter_name} is missing health, post or runner function")
            continue

        registry[adapter_name] = module
    return registry


ADAPTERS: dict[str, Svc] = load_adapters()


class Platform(Enum):
    # Discord = "discord"
    Instagram = "instagram"
    X = "x"
    # Telegram = "telegram"
    Facebook = "facebook"
    # Youtube = "youtube"

    @property
    def adapter(self) -> Svc:
        try:
            return ADAPTERS[self.value]
        except KeyError:
            raise HTTPException(404, "adapter is missing")

    @property
    def shapes(self) -> BaseModel:
        return {self.X: XPost, self.Instagram: IPost, self.Facebook: FPost}[self]
