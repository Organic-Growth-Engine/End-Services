import logging
import subprocess
from pathlib import Path

import gateway
from gateway.client import get_http_client
from gateway.config import telegram_env
from gateway.shapes.svc import HealthResponse

logger = logging.getLogger(__name__)

URL = "http://127.0.0.1"
PORT = "8004"


def _runner() -> subprocess.Popen:
    logger.info("Telegram runner init!")
    svc_dir: Path = Path(
        f"{gateway.__path__[0]}/../../../services/bot/telegram"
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
        env=telegram_env,
    )


def health() -> HealthResponse:
    response = get_http_client().get(f"{URL}:{PORT}health")
    response = response.json()
    logger.debug(f"health endpoint {response=}")
    return HealthResponse(**response)


def post():
    return {"posting": "healthy"}
