from typing import Any

from pydantic import BaseModel, Field


class MediaItem(BaseModel):
    type: str
    url: str
    caption: str | None = None
    parse_mode: str | None = None


class PublishRequest(BaseModel):
    content: str | None = None
    media: list[MediaItem] = Field(default_factory=list)
    parse_mode: str | None = None
    # Defaults to configured CHAT_IDS when omitted.
    chats: list[int | str] | None = None


class ChatResult(BaseModel):
    chat: int | str
    ok: bool
    message_id: int | None = None
    error: str | None = None


class PublishResult(BaseModel):
    ok: bool
    results: list[ChatResult]
