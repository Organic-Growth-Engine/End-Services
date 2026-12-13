import logging
import subprocess
from pathlib import Path

import gateway
from gateway.client import get_http_client
from gateway.config import instagram_env
from gateway.shapes.instagram import IPost

logger = logging.getLogger(__name__)

URL = "http://127.0.0.1"
PORT = "8002"


def runner():
    logger.info("Instagram runner init!")
    logger.debug(f"Instagram runner ran with {instagram_env=}")
    svc_dir: Path = Path(
        f"{gateway.__path__[0]}/../../../services/meta_service/instagram"
    ).resolve()
    subprocess.run(
        ["uv", "run", "uvicorn", "main:app", "--port", PORT],
        check=True,
        cwd=svc_dir,
        env=instagram_env,
    )


def health():
    response = get_http_client().get(f"{URL}:{PORT}/health")
    response = response.json()
    logger.debug(f"health endpoint {response=}")
    return response


def post(data: IPost):
    response = get_http_client().post(f"{URL}:{PORT}/publish", json=data.json())
    response, status_code = response.json(), response.status_code
    if status_code == 200:
        response["status"] = "success"
    else:
        response["status"] = "fail"
    logger.debug(f"post endpoint {data=} {response=}")
    return response
