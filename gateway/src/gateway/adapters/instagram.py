import logging
import subprocess
from pathlib import Path

import gateway
from gateway.client import get_http_client
from gateway.config import instagram_env
from gateway.shapes.instagram import IPost
from gateway.shapes.svc import HealthResponse

logger = logging.getLogger(__name__)

URL = "http://127.0.0.1"
PORT = "8002"


def runner() -> subprocess.Popen:
    logger.info("Instagram runner init!")
    svc_dir: Path = Path(
        f"{gateway.__path__[0]}/../../../services/meta_service/instagram"
    ).resolve()
    return subprocess.Popen(
        ["uv", "run", "uvicorn", "main:app", "--port", PORT],
        cwd=svc_dir,
        env=instagram_env,
    )


def health() -> HealthResponse:
    response = get_http_client().get(f"{URL}:{PORT}/health")
    response = response.json()
    logger.debug(f"health endpoint {response=}")
    return HealthResponse(**response)


def post(data: IPost):
    response = get_http_client().post(
        f"{URL}:{PORT}/publish", json=data.model_dump(mode="json")
    )
    response.raise_for_status()
    response, status_code = response.json(), response.status_code
    if status_code == 200:
        response["status"] = "success"
    else:
        response["status"] = "fail"
    logger.debug(f"post endpoint {data=} {response=}")
    return response
