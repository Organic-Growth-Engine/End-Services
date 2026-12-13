import logging
import subprocess
from pathlib import Path

import gateway
from gateway.client import get_http_client
from gateway.config import telegram_env

logger = logging.getLogger(__name__)

URL = "http://127.0.0.1"
PORT = "8004"


def runner():
    logger.info("Telegram runner init!")
    logger.debug(f"Telegram runner ran with {telegram_env=}")
    svc_dir: Path = Path(
        f"{gateway.__path__[0]}/../../../services/bot/telegram"
    ).resolve()
    subprocess.run(
        ["uv", "run", "uvicorn", "main:app", "--port", PORT],
        check=True,
        cwd=svc_dir,
        env=telegram_env,
    )


def health():
    response = get_http_client().get(f"{URL}:{PORT}health")
    return response.json()


def post():
    return {"posting": "healthy"}
