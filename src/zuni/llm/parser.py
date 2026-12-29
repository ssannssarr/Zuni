from typing import Any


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


class OpenAICompletions:
    def __init__(self, data: dict[str, Any]):
        self.data = data

    @property
    def model(self) -> str:
        return self.data.get("model", "")

    @property
    def choices(self) -> list[dict[str, Any]]:
        return self.data.get("choices", [])

    @property
    def output_text(self) -> str:
        return self.choices[0].get("message", {}).get("content", "")

    @property
    def reasoning_text(self) -> str:
        return self.choices[0].get("message", {}).get("reasoning", "")
