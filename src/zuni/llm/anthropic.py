from typing import Any

import httpx

from zuni.llm.base import CONFIG, BaseClient
from zuni.llm.parser import *


class Messages(BaseClient):
    def _payload(self, chat: list[dict[str, str]]):
        data: dict[str, Any] = {"model": CONFIG.model, "messages": chat}

        return data

    def _parse(self, res: httpx.Response):
        return AnthropicMessages(res.json())

    async def create(
        self,
        chat: list[dict[str, Any]],
    ):
        res = await self._send(url="/messages", json=self._payload(chat=chat))

        return res
