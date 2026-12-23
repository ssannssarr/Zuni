"This file contains the all data classes that are needed"

from dataclasses import dataclass
from typing import Any, Literal


@dataclass
class Auth:
    base_url: str
    api_key: str
    model: str


class Chat:
    def __init__(self) -> None:
        self.history = []

    def add_msg(
        self,
        role: Literal["user", "system", "assistant", "tool_result"],
        content: str,
    ) -> None:
        self.history.append({"role": role, "content": content})

    def get_history(self) -> list[dict[str, str]]:
        return self.history


class OpenAIResponse:
    def __init__(self, data: dict[str, Any]):
        self._data = data

    @property
    def model(self):
        return self._data.get("model", "")

    @property
    def output(self):
        return self._data.get("output", [])

    @property
    def output_text(self):
        texts: list[str] = []

        for item in self.output:
            if item.get("type") == "message":
                for content in item.get("content", []):
                    if content.get("type") == "output_text":
                        texts.append(content.get("text", ""))

        return "\n".join(texts)

    @property
    def reasoning_text(self):
        reasoning_texts: list[str] = []

        for item in self.output:
            if item.get("type") == "reasoning":
                for content in item.get("content", []):
                    if content.get("type") == "reasoning_text":
                        reasoning_texts.append(content.get("text", ""))

        return "\n".join(reasoning_texts)
