from typing import Any
import httpx2
from zuni import Config


class OpenAI:
    def __init__(self):
        self.client = httpx2.AsyncClient(base_url=Config.base_url)

    def headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Bearer {Config.api_key}",
            "Content-Type": "application/json",
        }

    def payload(
        self,
        chat: list[dict[str, str]] | None,
        tools: list[dict[str, Any]] | None = None,
    ) -> dict[str, Any]:
        data = {"model": Config.model, "input": chat}
        if tools is not None:
            data["tools"] = tools

        return data

    async def call(
        self,
        chat: list[dict[str, str]] | None,
        tools: list[dict[str, Any]] | None = None,
    ):
        res = await self.client.post(
            url="/responses",
            headers=self.headers(),
            json=self.payload(tools=tools, chat=chat),
        )
        return res.json()
