from enum import Enum
from typing import List, Literal

from pydantic import BaseModel


class MediaType(Enum):
    Image = "image"
    Gif = "gif"
    Video = "video"


class Media(BaseModel):
    type: MediaType
    url: str
    alt_text: str


class Thread(BaseModel):
    text: str = " "  # Requires one text or media to be present
    media: Media | None


class XPost(BaseModel):
    text: str
    media: List[Media]
    made_with_ai: bool
    paid_partnership: bool
    thread: List[Thread]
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
