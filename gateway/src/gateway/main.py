import logging
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from gateway import runner
from gateway.client import close_http_client
from gateway.operations import router

logging.basicConfig(level=logging.DEBUG, format="%(levelname)s: %(name)s  %(message)s")

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    close_http_client()


app = FastAPI(lifespan=lifespan)


app.include_router(router)


def main():
    runner.load_adapters()
    uvicorn.run(app, host="127.0.0.1", port=4444)
