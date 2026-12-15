import logging

from fastapi import APIRouter
from fastapi.exceptions import HTTPException
from httpx import Response

from gateway.metadata_service import generate_metadata
from gateway.platform import Platform
from gateway.shapes.facebook import FPost
from gateway.shapes.instagram import IPost
from gateway.shapes.metadata import MetaDataGen, MetaDataPost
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
):
    if "" in (data.title, data.description):
        raise HTTPException(status_code=422)
    if platforms is None:
        platforms = [Platform(x.lower()) for x in Platform.__members__]
    try:
        ai_resp = await generate_metadata(
            platforms=platforms,
            data=data,
        )
    except Exception as e:  # noqa BLE001
        logger.error(e)
        return Response(status_code=500, json={"status": "fail", "error": str(e)})
    return ai_resp


@router.post("/metadata/post")
async def metadata_post(data: MetaDataPost):
    results = {}
    for platform in data.model_fields_set:
        logger.debug(
            f"{platform=} \n\n data={data} \n\n attr={getattr(data, platform)}"
        )

        results[platform] = Platform(platform.lower()).adapter.post(
            getattr(data, platform)
        )
    return results


@router.post("/post/instagram")
async def instagram_post(data: IPost):
    return Platform.Instagram.adapter.post(data)


@router.post("/post/x")
async def x_post(data: XPost):
    return Platform.X.adapter.post(data)


@router.post("/post/facebook")
async def facebook_post(data: FPost):
    return Platform.Instagram.adapter.post(data)
