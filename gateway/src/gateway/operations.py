import importlib
import pkgutil
from enum import Enum, nonmember
from types import ModuleType
from typing import Dict, List

from fastapi import APIRouter, HTTPException

from gateway import adapters
from gateway.shapes.facebook import FPost
from gateway.shapes.instagram import IPost
from gateway.shapes.svc import Svc
from gateway.shapes.x import XPost

router = APIRouter()


def load_adapters() -> Dict[str, Svc]:
    registry = {}

    for adapter in pkgutil.walk_packages(adapters.__path__, f"{adapters.__name__}."):
        module = importlib.import_module(adapter.name)
        adapter_name = adapter.name.split(".")[-1]

        if not (hasattr(module, "health") and hasattr(module, "post")):
            raise NotImplementedError(
                f"{adapter_name} is missing health or post function"
            )
            continue

        registry[adapter_name] = module
    return registry


ADAPTERS: Dict[str, Svc] = load_adapters()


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


@router.get("/health/{platform}")
async def health(platform: Platform):
    return platform.adapter.health()


@router.get("/platform")
async def get_platform():
    platforms = set()
    for platform in Platform.__members__:
        platforms.add(platform)
    return platforms


@router.post("/post/instagram")
async def instagram_post(data: IPost):
    return Platform.Instagram.adapter.post(data)


@router.post("/post/x")
async def x_post(data: XPost):
    return Platform.X.adapter.post(data)


@router.post("/post/facebook")
async def facebook_post(data: FPost):
    return Platform.Instagram.adapter.post(data)
