from typing import Literal

from pydantic import BaseModel, Field, HttpUrl


class MetaDataGen(BaseModel):
    title: str = Field(min_length=1)
    description: str = Field(min_length=1)
    media_type: Literal["image", "video"]
    media_url: HttpUrl
