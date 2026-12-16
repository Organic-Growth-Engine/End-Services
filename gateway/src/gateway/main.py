import logging
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from gateway import runner
from gateway.client import close_http_client
from gateway.operations import router

logging.basicConfig(
    level=logging.WARNING, format="%(levelname)s: %(name)s  %(message)s"
)
logging.getLogger("gateway").setLevel(logging.DEBUG)

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    close_http_client()


app = FastAPI(lifespan=lifespan)


app.include_router(router)


def main():
    runner.run_adapter_runner()
    uvicorn.run(
        app, host="0.0.0.0", port=8000, access_log=False, log_level=logging.WARNING
    )
