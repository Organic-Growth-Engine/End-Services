import logging

from fastapi import APIRouter
from fastapi.exceptions import HTTPException

from gateway.metadata_service import ThinkLevel, generate_metadata
from gateway.platform import Platform
from gateway.shapes.facebook import FPost
from gateway.shapes.instagram import IPost
from gateway.shapes.metadata import MetaDataGen
from gateway.shapes.x import XPost

router = APIRouter()

logger = logging.getLogger(__name__)


@router.get("/health/{platform}")
async def health(platform: Platform):
    return platform.adapter.health()


@router.get("/platform")
async def get_platform():
    platforms = set()
    for platform in Platform.__members__:
        platforms.add(platform)
    return platforms


@router.post("/metadata/gen")
async def metadata_gen_post(
    data: MetaDataGen,
    platforms: list[Platform] | None = None,
    think: ThinkLevel = ThinkLevel.NO,
):
    if platforms is None:
        platforms = [Platform(x.lower()) for x in Platform.__members__]
    try:
        ai_resp = await generate_metadata(
            platforms=platforms,
            think_level=think,
            data=data,
        )
    except Exception as e:  # noqa BLE001
        logger.error(e)
        raise HTTPException(
            status_code=500, detail={"status": "error", "error": str(e)}
        )
    logger.debug(f"{data=}\n\n{ai_resp=}")
    return ai_resp


@router.post("/post/instagram")
async def instagram_post(data: IPost):
    return Platform.Instagram.adapter.post(data)


@router.post("/post/x")
async def x_post(data: XPost):
    return Platform.X.adapter.post(data)


@router.post("/post/facebook")
async def facebook_post(data: FPost):
    return Platform.Facebook.adapter.post(data)
