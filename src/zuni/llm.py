from typing import Any
import httpx
from zuni.config import GetConfig

Config = GetConfig().auth()


class ComVars:
    def __init__(self):
        self._client = httpx.AsyncClient(base_url=Config.base_url, timeout=60)

    def _headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Bearer {Config.api_key}",
            "Content-Type": "application/json",
        }

    def _payload(
        self,
        chat: list[dict[str, str]] | None,
        tools: list[dict[str, Any]] | None = None,
    ) -> dict[str, Any]:
        data = {"model": Config.model, "input": chat}
        if tools is not None:
            data["tools"] = tools

        return data


class Responses(ComVars):
    async def create(
        self, chat: list[dict[str, str]], tools: list[dict[str, Any]] | None = None
    ):
        res = await self._client.post(
            url="/responses",
            headers=self._headers(),
            json=self._payload(chat=chat, tools=tools),
        )
        return res.json()
