from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

import config
from publisher import XPublisher
from schemas import AccountProfile, DeleteResult, PostId, PublishRequest, PublishResult
from x_client import XClient


def get_client() -> XClient:
    return XClient(
        config.API_KEY,
        config.API_SECRET,
        config.ACCESS_TOKEN,
        config.ACCESS_TOKEN_SECRET,
        base_url=config.API_BASE_URL,
        timeout=config.REQUEST_TIMEOUT,
    )


Client = Annotated[XClient, Depends(get_client)]


def get_publisher(client: Client) -> XPublisher:
    return XPublisher(client)


Publisher = Annotated[XPublisher, Depends(get_publisher)]

router = APIRouter()


@router.get("/health", tags=["service"])
async def health() -> JSONResponse:
    checks: dict[str, object] = {}
    required = {
        "X_API_KEY": getattr(config, "API_KEY", ""),
        "X_API_SECRET": getattr(config, "API_SECRET", ""),
        "X_ACCESS_TOKEN": getattr(config, "ACCESS_TOKEN", ""),
        "X_ACCESS_TOKEN_SECRET": getattr(config, "ACCESS_TOKEN_SECRET", ""),
    }
    missing = [name for name, value in required.items() if not value]
    checks["config"] = {"ok": not missing, "missing": missing}
    if missing:
        return JSONResponse(
            status_code=503,
            content={
                "status": "error",
                "ready": False,
                "service": "x",
                "checks": checks,
            },
        )

    try:
        client = XClient(
            config.API_KEY,
            config.API_SECRET,
            config.ACCESS_TOKEN,
            config.ACCESS_TOKEN_SECRET,
            base_url=getattr(config, "API_BASE_URL", "https://api.x.com"),
            timeout=getattr(config, "REQUEST_TIMEOUT", 60.0),
        )
        account = await client.get_me()
        checks["api"] = {"ok": True, "user_id": account.get("id")}
        return JSONResponse(
            status_code=200,
            content={
                "status": "ok",
                "ready": True,
                "service": "x",
                "checks": checks,
            },
        )
    except Exception as exc:
        checks["api"] = {"ok": False, "error": str(exc)}
        return JSONResponse(
            status_code=503,
            content={
                "status": "error",
                "ready": False,
                "service": "x",
                "checks": checks,
            },
        )


@router.get("/account", response_model=AccountProfile, tags=["account"])
async def get_account(client: Client) -> AccountProfile:
    return AccountProfile(**await client.get_me())


@router.post("/publish", response_model=PublishResult, tags=["publishing"])
async def publish(post: PublishRequest, publisher: Publisher) -> PublishResult:
    return await publisher.publish(post)


@router.delete("/posts/{post_id}", response_model=DeleteResult, tags=["publishing"])
async def delete_post(post_id: PostId, client: Client) -> DeleteResult:
    return DeleteResult(deleted=await client.delete_post(post_id))
