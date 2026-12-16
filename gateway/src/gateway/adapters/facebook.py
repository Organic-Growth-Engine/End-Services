import logging
import subprocess
from pathlib import Path

import gateway
from gateway.client import forward_post, get_http_client
from gateway.config import facebook_env
from gateway.shapes.facebook import FPost
from gateway.shapes.svc import HealthResponse

logger = logging.getLogger(__name__)

URL = "http://127.0.0.1"
PORT = "8003"


def runner() -> subprocess.Popen:
    logger.info("Facebook runner init!")
    svc_dir: Path = Path(
        f"{gateway.__path__[0]}/../../../services/meta_service/facebook"
    ).resolve()
    return subprocess.Popen(
        [
            "uv",
            "run",
            "uvicorn",
            "main:app",
            "--port",
            PORT,
            "--no-access-log",
            "--log-level",
            "warning",
        ],
        cwd=svc_dir,
        env=facebook_env,
    )


def health() -> HealthResponse:
    response = get_http_client().get(f"{URL}:{PORT}/health")
    response = response.json()
    logger.debug(f"health endpoint {response=}")
    return HealthResponse(**response)


def post(data: FPost):
    response = forward_post(f"{URL}:{PORT}/publish", data)
    logger.debug(f"post endpoint {data=} {response.status_code=} {response.body=}")
    return response
