from typing import Literal

from pydantic import BaseModel, Field, HttpUrl

from gateway.shapes.facebook import FPost
from gateway.shapes.instagram import IPost
from gateway.shapes.x import XPost


class MetaDataGen(BaseModel):
    title: str = Field(min_length=1)
    description: str = Field(min_length=1)
    media_type: Literal["image", "video"]
    media_url: HttpUrl


class MetaDataPost(BaseModel):
    X: XPost | None = None
    Instagram: IPost | None = None
    Facebook: FPost | None = None
