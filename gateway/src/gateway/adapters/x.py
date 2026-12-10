import logging
import subprocess
from pathlib import Path

import uvicorn

import gateway
from gateway.client import get_http_client
from gateway.shapes.x import Post

logger = logging.getLogger(__name__)

PORT = "8001"


def runner():
    logger.info("X runner init!")
    svc_dir: Path = Path(f"{gateway.__path__[0]}/../../../services/x/src").resolve()
    subprocess.run(
        ["uv", "run", "uvicorn", "main:app", "--port", PORT], check=True, cwd=svc_dir
    )


def health():
    response = get_http_client().get(f"http://127.0.0.1:{PORT}/health")
    response = response.json()
    logger.debug(f"health endpoint {response=}")
    return response


def post(data: Post):
    response = get_http_client().post(f"http://127.0.0.1:{PORT}/publish", json=data)
    response = response.json()
    logger.debug(f"post endpoint {data=} {response=}")
    return response
