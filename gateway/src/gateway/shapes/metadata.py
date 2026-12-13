from typing import Literal

from pydantic import BaseModel, HttpUrl

from gateway.shapes.facebook import FPost
from gateway.shapes.instagram import IPost
from gateway.shapes.x import XPost


class MetaDataGen(BaseModel):
    title: str
    description: str
    media_type: Literal["image", "video"]
    media_url: HttpUrl


class MetaDataPost(BaseModel):
    X: XPost | None = None
    Instagram: IPost | None = None
    Facebook: FPost | None = None
