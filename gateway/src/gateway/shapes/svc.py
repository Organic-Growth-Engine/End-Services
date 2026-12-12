from types import ModuleType
from typing import overload

from httpx import Response
from pydantic import BaseModel

from gateway.shapes.facebook import FPost
from gateway.shapes.instagram import IPost
from gateway.shapes.x import XPost


class Svc(ModuleType):
    def health(self):
        """Returns service health"""

    @overload
    def post(self, data: XPost) -> Response:
        """Post the entity via X service"""

    @overload
    def post(self, data: FPost) -> Response:
        """Post the entity via Facebook service"""

    @overload
    def post(self, data: IPost) -> Response:
        """Post the entity via Instagram service"""

    def post(self, data: BaseModel) -> Response:
        """Post the entity via service"""
        raise NotImplementedError()
