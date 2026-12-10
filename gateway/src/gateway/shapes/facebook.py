from typing import List, Literal

from pydantic import BaseModel


class BaseMediaType(BaseModel):
    url: str


class ImageType(BaseMediaType):
    type: Literal["IMAGE", "STORY_IMAGE"]
    alt_text: str


class VideoType(BaseMediaType):
    type: Literal["VIDEO"]
    title: str
    description: str
    wait: bool


class ReelType(BaseMediaType):
    type: Literal["REELS"]
    title: str
    description: str
    is_ai_generated: bool


class StoryVideoType(BaseMediaType):
    type: Literal["STORY_VIDEO"]
    is_ai_generated: bool


class FPost(BaseModel):
    message: str
    link: str | None
    place_id: str | None
    media: List[StoryVideoType | ReelType | VideoType | ImageType]
