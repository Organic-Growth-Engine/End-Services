from types import ModuleType


class Svc(ModuleType):
    def health(self):
        """Returns service health"""

    def post(self):
        """Post the entity via service"""
