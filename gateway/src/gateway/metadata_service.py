import asyncio
import json
import logging
from enum import Enum

from ollama import AsyncClient
from pydantic import BaseModel

from gateway.platform import Platform
from gateway.shapes.metadata import MetaDataGen

client: AsyncClient | None = None


logger = logging.getLogger(__name__)


def _get_client() -> AsyncClient:
    global client
    if client is None:
        client = AsyncClient()
    return client


class ThinkLevel(Enum):
    NO = False
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

    def next(self):
        if self == ThinkLevel.NO:
            return self.LOW
        elif self == ThinkLevel.LOW:
            return ThinkLevel.MEDIUM
        elif self == ThinkLevel.MEDIUM:
            return ThinkLevel.HIGH
        else:
            return ThinkLevel.HIGH


async def ai_interact[T: BaseModel](
    platform: Platform,
    chat: MetaDataGen,
    shape: T,
    think_level: ThinkLevel = ThinkLevel.NO,
) -> T:
    message = [
        {
            "role": "system",
            "content": f"You are a helpful assistant that generates {platform.value} social media metadata from generic input. The metadata should be seo optimized and follow the {platform.value} platform's best practices in order to maximize engagement and reach",
        },
        {
            "role": "user",
            "content": str(chat.model_dump_json()),
        },
        {
            "role": "user",
            "content": f"Please respond in the following JSON format:\n{json.dumps(shape.model_json_schema(), indent=2)}",
        },
        {
            "role": "user",
            "content": "Please respond with only the JSON object, no additional text.",
        },
    ]

    response = await _get_client().chat(
        model="gemma4",
        messages=message,
        format=shape.model_json_schema(),
        think=think_level.value,
    )
    try:
        return shape.model_validate_json(response["message"]["content"])
    except ValueError as e:
        next_think_lvl = think_level.next()
        logger.debug(
            f"Failed to validate response: {response['message']['content']} Current think level: {think_level.value}, Retrying with Think={next_think_lvl.value}"
        )
        if next_think_lvl == think_level:
            raise ValueError(
                f"Failed to validate response at {think_level.value=}"
            ) from e
        return await ai_interact(platform, chat, shape, next_think_lvl)


async def generate_metadata(
    data: MetaDataGen,
    platforms: list[Platform],
    think_level: ThinkLevel = ThinkLevel.NO,
) -> dict[str, BaseModel]:
    """Generates all platforms fields from generic input"""
    tasks = [ai_interact(p, data, p.shapes, think_level) for p in platforms]
    results = await asyncio.gather(*tasks)
    return {p.name: r for p, r in zip(platforms, results)}
