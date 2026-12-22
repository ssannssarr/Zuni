from __future__ import annotations

import asyncio
from typing import Any

import httpx

from zuni.classes import OpenAIResponse
from zuni.config import Auth, GetConfig
from zuni.errors import *

CONFIG: Auth = GetConfig().auth()
RETRY_STATUS: set[int] = {429, 500, 502, 503, 504}


class Responses:
    def __init__(
        self,
        retries: int = 4,
        timeout: float = 60.0,
    ) -> None:
        self.timeout = timeout
        self.retries = retries
        self._client = httpx.AsyncClient(
            base_url=CONFIG.base_url,
            headers={
                "Authorization": f"Bearer {CONFIG.api_key}",
                "Content-Type": "application/json",
            },
            timeout=timeout,
        )

    # <----- internals ------>
    def _payload(
        self, chat: list[dict[str, str]], tools: list[dict[str, Any]] | None = None
    ):
        body = {"model": CONFIG.model, "input": chat}
        if tools is not None:
            body["tools"] = tools
        return body

    async def create(
        self, chat: list[dict[str, str]], tools: list[dict[str, Any]] | None = None
    ):
        last_error: ZuniError | None = None
        for attempt in range(self.retries + 1):
            delay = float(2**attempt)
            try:
                res = await self._client.post(
                    url="/responses", json=self._payload(chat=chat, tools=tools)
                )
            except httpx.TimeoutException:
                last_error = NetworkError(
                    f"The request timed out after {self.timeout:.0f}s"
                )
            except httpx.ConnectError:
                last_error = NetworkError(
                    f"Could not connect to {CONFIG.base_url}."
                    "Check your network connection and base_url."
                )
            except httpx.HTTPError as exc:
                last_error = NetworkError(f"Network Error: {exc}")
            else:
                if res.status_code not in RETRY_STATUS:
                    return self._parse(res)
                last_error = self._error_for(res)
                delay = self._retry_after(res, delay)

            if attempt < self.retries:
                await asyncio.sleep(delay)

        if last_error is None:
            last_error = APIError("The request failed for unkown reason.")

        raise last_error

    def _parse(self, res: httpx.Response) -> dict[str, Any]:
        if res.status_code >= 400:
            raise self._error_for(res)
        try:
            data: dict[str, Any] = res.json()
        except ValueError:
            raise APIError("The API returned invalid JSON.") from None

        if isinstance(data, dict) and "error" in data and "output" not in data:
            raise APIError(f"API Error: {self._extract_message(data)}")

        return OpenAIResponse(data)

    def _error_for(self, res: httpx.Response):
        status = res.status_code
        message = self._message(res)
        if status in (401, 403):
            return AuthError(f"The API rejected your key ({status}): {message} ")
        if status == 429:
            return RateLimitError(f"Rate Limited by API: {message}")
        return APIError(f"API Error({status}): {message}")

    def _message(self, res: httpx.Response) -> str:
        try:
            return self._extract_message(res.json())
        except ValueError:
            return res.text[:200].strip() or "no informations provided."

    @staticmethod
    def _extract_message(data: object) -> str:
        if isinstance(data, dict):
            error = data.get("error", data)
            if isinstance(error, dict):
                return str(error.get("message") or error)
        return str(data)

    @staticmethod
    def _retry_after(
        res: httpx.Response,
        default: float,
    ) -> float:
        value = res.headers.get("retry-after", "")
        try:
            return min(float(value), 10.0)
        except ValueError:
            return default
