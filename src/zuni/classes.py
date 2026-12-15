"This file contains the all data classes that are needed"

from dataclasses import dataclass
from typing import Literal


@dataclass
class Auth:
    base_url: str | None
    api_key: str | None
    model: str | None


@dataclass
class Chat:
    def __init__(self) -> None:
        self.history = []

    def add_msg(
        self,
        role: Literal["user", "system", "assistat"],
        content: str,
    ) -> None:
        self.history.append({"role": role, "content": content})

    def get_history(self) -> list[dict[str, str]]:
        return self.history
