from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from gateway.client import close_http_client
from gateway.operations import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    close_http_client()


app = FastAPI(lifespan=lifespan)


app.include_router(router)

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=4444)
