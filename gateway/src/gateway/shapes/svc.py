from types import ModuleType

from gateway.shapes.facebook import FPost
from gateway.shapes.instagram import IPost
from gateway.shapes.x import XPost


class Svc(ModuleType):
    def health(self):
        """Returns service health"""

    def post(self, data: XPost | IPost | FPost):
        """Post the entity via X service"""

    def runner(self):
        """Brings the service online"""
