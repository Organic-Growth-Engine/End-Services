import logging

import httpx
from fastapi.responses import JSONResponse
from pydantic import BaseModel

_client: httpx.Client | None = None

logger = logging.getLogger(__name__)


def get_http_client() -> httpx.Client:
    global _client
    if _client is None or _client.is_closed:
        _client = httpx.Client(timeout=30)
    return _client


def close_http_client() -> None:
    global _client
    if _client:
        _client.close()
        _client = None


def forward_post(url: str, data: BaseModel):
    try:
        response = get_http_client().post(url, json=data.model_dump(mode="json"))
    except httpx.HTTPError as error:
        logger.error(error)
        return JSONResponse(
            status_code=502, content={"status": "error", "errort": str(error)}
        )

    try:
        body = response.json()
    except ValueError:
        body = {"errord": response.text}
    return JSONResponse(status_code=response.status_code, content=body)
