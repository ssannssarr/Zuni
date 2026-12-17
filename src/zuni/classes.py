"This file contains the all data classes that are needed"

from dataclasses import dataclass
from typing import Any, Literal


@dataclass
class Auth:
    base_url: str | None
    api_key: str | None
    model: str | None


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


@dataclass
class FunctionCall:
    name: str
    args: Any


@dataclass
class LlmResponse:
    model: str
    output: list[dict[str, Any]]
    output_text: str
    resoning_text: str
    is_function_call: bool
    function_call: FunctionCall
