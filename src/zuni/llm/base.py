from __future__ import annotations

import asyncio
import json
from abc import ABC, abstractmethod
from typing import Any

import httpx

from zuni.config import Auth, GetConfig
from zuni.errors import *

CONFIG: Auth = GetConfig().auth()
RETRY_STATUS: set[int] = {429, 500, 502, 503, 504}


class BaseClient(ABC):
    def __init__(self) -> None:
        self.retries: int = 4
        self.timeout: float = 60.0
        self.base_url: str = CONFIG.base_url
        self.headers: dict[str, str] = {
            "Authorization": f"Bearer {CONFIG.api_key}",
            "Content-Type": "application/json",
        }
        self._client = httpx.AsyncClient(
            base_url=self.base_url, timeout=self.timeout, headers=self.headers
        )

    async def _aclose(self):
        await self._client.aclose()

    async def _send(self, *args, **kwargs):
        last_error: ZuniError | None = None
        for attempt in range(self.retries + 1):
            delay = float(2**attempt)
            try:
                res = await self._client.post(*args, **kwargs)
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

    @abstractmethod
    def _parse(self, res: httpx.Response):
        """Parse provider specific API Response"""
        raise NotImplementedError

    def _error_for(self, res: httpx.Response) -> ZuniError:
        status_code: int = res.status_code
        message = self._message(res)
        if status_code in (401, 403):
            return AuthError(f"Authentication error ({status_code}): {message}")
        if status_code == 429:
            return RateLimitError(
                f"Rate Limited by the provider retry after sometime: {message}"
            )
        return APIError(f"Unknown API Error ({status_code}): {message}")

    def _message(self, res: httpx.Response) -> Any:
        try:
            return json.dumps(res.json(), indent=3)
        except ValueError:
            return (
                res.text[:200].strip() or f"No Information given by the {self.base_url}"
            )

    @staticmethod
    def _retry_after(res: httpx.Response, default: float) -> float:
        value: Any = res.headers.get("retry-after", "")
        try:
            return min(float(value), 10.0)
        except ValueError:
            return default
