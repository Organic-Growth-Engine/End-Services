import httpx

_client: httpx.Client | None = None


def get_http_client() -> httpx.Client:
    global _client
    if _client is None or _client.is_closed:
        _client = httpx.Client(timeout=30)
    return _client


def close_http_client() -> None:
    global _client
    if _client:
        _client.close()
        _client = None
