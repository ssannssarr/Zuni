from typing import Any
import httpx
from zuni.config import GetConfig

Config = GetConfig().auth()


class Responses:
    def __init__(self) -> None:
        self._client = httpx.AsyncClient(
            base_url=Config.base_url,
            headers={
                "Authorization": f"Bearer {Config.api_key}",
                "Cntent-Type": "application/json",
            },
        )

    def _payload(
        self, chat: list[dict[str, str]], tools: list[dict[str, Any]] | None = None
    ):
        data = {"model": Config.model, "input": chat}

        if tools:
            data["tools"] = tools

        return data

    def _parse(self, response: dict[str, Any]):
        model = response.get("model")
        output = response.get("output")
        if any(i for i in [model, output]) == None:
            pass

        map_content = {val["type"]: val for val in output}

        return ma

    async def create(
        self, chat: list[dict[str, str]], tools: list[dict[str, Any]] | None = None
    ):
        res = await self._client.post(
            url="/responses", json=self._payload(chat=chat, tools=tools)
        )

        if res.status_code != 200:
            pass
        return res
