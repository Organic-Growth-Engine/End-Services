from enum import Enum

from pydantic import BaseModel, HttpUrl


class MediaType(Enum):
    Image = "image"
    Gif = "gif"
    Video = "video"


class Media(BaseModel):
    type: MediaType
    url: HttpUrl
    alt_text: str


class Thread(BaseModel):
    text: str = " "  # Requires one text or media to be present
    media: Media | None


class XPost(BaseModel):
    text: str
    media: list[Media]
    made_with_ai: bool
    paid_partnership: bool
    thread: list[Thread] | None = None
    allow_url: bool
    """ TODO: Implement following params later
    "poll": {
        "options": [
          "string",
          "string"
        ],
        "duration_minutes": 5
    },
    "reply_to_post_id": "42327320859223",
    "reply_settings": "following",
    """
