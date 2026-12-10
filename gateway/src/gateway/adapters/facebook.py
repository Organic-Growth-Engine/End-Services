import logging
import subprocess
from pathlib import Path

import uvicorn

import gateway
from gateway.client import get_http_client

logger = logging.getLogger(__name__)

URL = "http://127.0.0.1"
PORT = "8003"


def runner():
    logger.info("Facebook runner init!")
    svc_dir: Path = Path(
        f"{gateway.__path__[0]}/../../../services/meta_service/facebook"
    ).resolve()
    subprocess.run(
        ["uv", "run", "uvicorn", "main:app", "--port", PORT], check=True, cwd=svc_dir
    )


def health():
    response = get_http_client().get(f"{URL}:{PORT}/health")
    response = response.json()
    logger.debug(f"health endpoint {response=}")
    return response


def post():
    return {"posting": "healthy"}
