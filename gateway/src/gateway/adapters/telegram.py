import uvicorn

import gateway


def runner():
    uvicorn.run(
        "main:app",
        app_dir=f"{gateway.__path__[0]}/../../../services/bot/telegram",
        host="0.0.0.0",
        port=8003,
    )
