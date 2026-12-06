import uvicorn

import gateway
from gateway.client import get_http_client


def runner():
    uvicorn.run(
        "main:app",
        app_dir=f"{gateway.__path__[0]}/../../../services/meta_service/facebook",
        host="0.0.0.0",
        port=8002,
    )


def health():
    response = get_http_client().get("http://127.0.0.1:8002/health")
    return response.json()


def post():
    return {"posting": "healthy"}
