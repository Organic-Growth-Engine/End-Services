from enum import Enum
from typing import Literal

from pydantic import BaseModel, HttpUrl


class UserTag(BaseModel):
    username: str
    x: int
    y: int


class MediaTypeEnum(Enum):
    Image = "IMAGE"
    Video = "VIDEO"
    Reels = "REELS"
    Story_Image = "STORY_IMAGE"
    Story_Video = "STORY_VIDEO"


class BaseType(BaseModel):
    url: HttpUrl
    user_tags: list[UserTag]


class ImageType(BaseType):
    type: Literal["IMAGE"]
    alt_text: str


class VideoType(BaseType):
    type: Literal["VIDEO"]
    thumb_offset: int


class ReelType(BaseType):
    type: Literal["REELS"]
    thumb_offset: int
    cover_url: HttpUrl
    share_to_feed: bool
    audio_name: str


class StoryType(BaseType):
    type: Literal["STORY_VIDEO", "STORY_IMAGE"]


class IPost(BaseModel):
    caption: str
    location_id: str
    collaborators: list[str]
    media: list[
        ImageType | VideoType | ReelType | StoryType
    ]  # Hoping this will be hetrogenous collection
