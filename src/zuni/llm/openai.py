import json
from typing import Any

import httpx

from zuni.errors import *
from zuni.llm.base import CONFIG, BaseClient
from zuni.llm.parser import *


class Responses(BaseClient):
    def _payload(
        self, chat: list[dict[str, str]], tools: list[dict[str, Any]] | None = None
    ):
        body = {"model": CONFIG.model, "input": chat}
        if tools is not None:
            body["tools"] = tools
        return body

    def _parse(self, res: httpx.Response) -> dict[str, Any]:
        if res.status_code >= 400:
            raise self._error_for(res)
        try:
            data: dict[str, Any] = res.json()
        except ValueError:
            raise APIError("The API returned invalid JSON.") from None

        if isinstance(data, dict) and "error" in data and "output" not in data:
            raise APIError(f"API Error: {json.dumps(data, indent=3)}")

        return OpenAIResponse(data)

    async def create(
        self,
        chat: list[dict[str, Any]],
        tools: list[dict[str, Any]] | None = None,
    ):
        res = await self._send(
            url="/responses", json=self._payload(chat=chat, tools=tools)
        )
        return res


class Completions(BaseClient):
    def _payload(
        self, chat: list[dict[str, str]], tools: list[dict[str, Any]] | None = None
    ):
        body = {"model": CONFIG.model, "input": chat}
        if tools is not None:
            body["tools"] = tools
        return body

    def _parse(self, res: httpx.Response):
        return OpenAICompletions(res.json())

    async def create(
        self,
        chat: list[dict[str, Any]],
        tools: list[dict[str, Any]] | None = None,
    ):
        res = await self._send(
            url="/chat/completions", json=self._payload(chat=chat, tools=tools)
        )
        return res
