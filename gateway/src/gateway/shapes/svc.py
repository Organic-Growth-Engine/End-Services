import subprocess
from typing import Literal, Protocol, runtime_checkable

from fastapi import Response
from pydantic import BaseModel

from gateway.shapes.facebook import FPost
from gateway.shapes.instagram import IPost
from gateway.shapes.x import XPost


class HealthResponse(BaseModel):
    status: Literal["ok", "fail"]


@runtime_checkable
class Svc(Protocol):
    def health(self) -> HealthResponse:
        """Returns service health"""
        ...

    def post(self, data: XPost | IPost | FPost) -> Response:
        """Post the entity via X service"""
        ...

    def runner(self) -> subprocess.Popen:
        """Brings the service online"""
        ...
