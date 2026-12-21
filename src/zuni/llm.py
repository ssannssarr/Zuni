from typing import Any

import httpx

from zuni.classes import LLMResponse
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
        model: str = response.get("model")
        res_output: list[dict[str, Any]] = response.get("output")
        output = None
        output_text = None
        reasoning_text = None
        is_function_call = False
        function_args = None
        function_name = None

        for val in res_output:
            match val["type"]:
                case "message":
                    output_text: str = val["content"][0]["text"]
                    output: dict[str, str] = {
                        "role": val["role"],
                        "content": output_text,
                    }

                case "reasoning":
                    reasoning_text: str = val["content"][0]["text"]

                case "function_call":
                    is_function_call: bool = True
                    function_name: str = val["name"]
                    function_args: dict[str, Any] = val["arguments"]

        return LLMResponse(
            model=model,
            output=output,
            output_text=output_text,
            resoning_text=reasoning_text,
            is_function_call=is_function_call,
            function_args=function_args,
            function_name=function_name,
        )

    async def create(
        self, chat: list[dict[str, str]], tools: list[dict[str, Any]] | None = None
    ):
        res = await self._client.post(
            url="/responses", json=self._payload(chat=chat, tools=tools)
        )

        if res.status_code != 200:
            pass

        parsed_res = self._parse(response=res.json())
        return parsed_res
