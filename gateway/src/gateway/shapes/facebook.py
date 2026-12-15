from typing import Literal

from pydantic import BaseModel, HttpUrl, model_validator


class BaseMediaType(BaseModel):
    url: HttpUrl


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
    media: list[StoryVideoType | ReelType | VideoType | ImageType]

    @model_validator(mode="after")
    def check_media_and_link(self):
        if self.link and self.media:
            raise ValueError("Media and link can't coexists")
        return self
