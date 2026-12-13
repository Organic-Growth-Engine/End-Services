import logging
import subprocess
from pathlib import Path

import gateway
from gateway.client import get_http_client
from gateway.config import x_env
from gateway.shapes.x import XPost

logger = logging.getLogger(__name__)

URL = "http://127.0.0.1"
PORT = "8001"


def runner():
    logger.info("X runner init!")
    svc_dir: Path = Path(f"{gateway.__path__[0]}/../../../services/x/src").resolve()
    logger.debug(f"X runner ran with {x_env=}")
    subprocess.run(
        ["uv", "run", "uvicorn", "main:app", "--port", PORT],
        check=True,
        cwd=svc_dir,
        env=x_env,
    )


def health():
    response = get_http_client().get(f"{URL}:{PORT}/health")
    response = response.json()
    logger.debug(f"health endpoint {response=}")
    return response


def post(data: XPost):
    response = get_http_client().post(f"{URL}:{PORT}/publish", json=data.json())
    response, status_code = response.json(), response.status_code
    if status_code == 200:
        response["status"] = "success"
    else:
        response["status"] = "fail"
    logger.debug(f"post endpoint {data=} {response=}")
    return response
