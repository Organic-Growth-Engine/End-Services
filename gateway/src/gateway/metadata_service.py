import asyncio
import json

from ollama import AsyncClient

from gateway.platform import Platform
from gateway.shapes.facebook import FPost
from gateway.shapes.instagram import IPost
from gateway.shapes.metadata import MetaDataGen
from gateway.shapes.x import XPost

client: AsyncClient | None = None


def _get_client() -> AsyncClient:
    global client
    if client is None:
        client = AsyncClient()
    return client


PostShapes = XPost | IPost | FPost


async def ai_interact(chat: MetaDataGen, format: dict) -> PostShapes:
    message = [
        {
            "role": "assistant",
            "content": "You are a super smart meta data generator.Your job is to generate metada from given input to asked output format",
        },
        {
            "role": "user",
            "content": str(chat.model_dump_json()),
        },
    ]

    response = await _get_client().chat(
        model="gemma4",
        messages=message,
        format=format,
        think=False,
    )
    return json.loads(response["message"]["content"])


async def generate_metadata(data: MetaDataGen, platforms: list[Platform]):
    """Generates all platforms fields from generic input"""
    tasks = set()
    for platform in platforms:
        tasks.add(ai_interact(data, platform.shapes.model_json_schema()))
    results = await asyncio.gather(*tasks)
    return zip(platforms, results)

    # await ai_interact(data)
