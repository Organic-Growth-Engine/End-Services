import logging
import subprocess
from pathlib import Path

from httpx import Response

import gateway
from gateway.client import get_http_client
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
        ["uv", "run", "uvicorn", "main:app", "--port", PORT],
        cwd=svc_dir,
        env=facebook_env,
    )


def health() -> HealthResponse:
    response = get_http_client().get(f"{URL}:{PORT}/health")
    response = response.json()
    logger.debug(f"health endpoint {response=}")
    return HealthResponse(**response)


def post(data: FPost):
    if data.media and data.link:
        return Response(
            status_code=400,
            json={
                "status": "fail",
                "error": "media and link can't be provided at sametime",
            },
        )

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
