from typing import Literal, Self

from pydantic import BaseModel, Field, HttpUrl, model_validator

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

    @model_validator(mode="after")
    def check_field(self) -> Self:
        if not (self.X and self.Instagram and self.Facebook):
            raise ValueError("Atleast one of the platform data should be supplied")
        return self
