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
class LLMResponse:
    model: str | None = None
    output: dict[str, str] | None = None
    output_text: str | None = None
    resoning_text: str | None = None
    is_function_call: bool = False
    function_args: dict[str, Any] | None = None
    function_name: str | None = None
