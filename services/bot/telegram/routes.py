from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from telegram import Bot

import config
from publisher import TelegramPublisher
from schemas import ChatResult, PublishRequest, PublishResult

router = APIRouter()


def _normalize_chat(chat: int | str) -> int | str:
    if isinstance(chat, str):
        chat = chat.strip()
        if not chat:
            raise ValueError("Chat must be a non-empty integer id or @username.")
        try:
            return int(chat)
        except ValueError:
            return chat
    if isinstance(chat, int) and not isinstance(chat, bool):
        return chat
    raise ValueError("Chat must be a non-empty integer id or @username.")


@router.get("/health", tags=["service"])
async def health() -> JSONResponse:
    checks: dict[str, object] = {}
    missing = []
    if not config.BOT_TOKEN:
        missing.append("BOT_TOKEN")
    if not config.CHAT_IDS:
        missing.append("CHAT_IDS")
    checks["config"] = {"ok": not missing, "missing": missing}
    if missing:
        return JSONResponse(
            status_code=503,
            content={
                "status": "error",
                "ready": False,
                "service": "telegram",
                "checks": checks,
            },
        )

    try:
        async with Bot(config.BOT_TOKEN) as bot:
            me = await bot.get_me()
        checks["api"] = {
            "ok": True,
            "bot_id": me.id,
            "username": me.username,
        }
        return JSONResponse(
            status_code=200,
            content={
                "status": "ok",
                "ready": True,
                "service": "telegram",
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
                "service": "telegram",
                "checks": checks,
            },
        )


@router.post("/publish", response_model=PublishResult, tags=["publishing"])
async def publish(post: PublishRequest) -> PublishResult:
    if not config.BOT_TOKEN:
        raise HTTPException(status_code=503, detail="BOT_TOKEN is not configured.")

    raw_chats = post.chats if post.chats is not None else config.CHAT_IDS
    if not raw_chats:
        raise HTTPException(status_code=400, detail="No target chats configured.")

    chats: list[int | str] = []
    for chat in raw_chats:
        try:
            normalized = _normalize_chat(chat)
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc
        if normalized not in chats:
            chats.append(normalized)

    if not post.content and not post.media:
        raise HTTPException(
            status_code=422, detail="Post must include content or media."
        )

    results: list[ChatResult] = []
    async with Bot(config.BOT_TOKEN) as bot:
        publisher = TelegramPublisher(bot)
        for chat in chats:
            try:
                result = await publisher.publish(
                    chat,
                    post.content,
                    [item.model_dump(exclude_none=True) for item in post.media],
                    parse_mode=post.parse_mode,
                )
                message_id = getattr(result, "message_id", None)
                if message_id is None and isinstance(result, list) and result:
                    message_id = getattr(result[0], "message_id", None)
                results.append(ChatResult(chat=chat, ok=True, message_id=message_id))
            except Exception as exc:
                results.append(ChatResult(chat=chat, ok=False, error=str(exc)))

    return PublishResult(ok=all(r.ok for r in results), results=results)
