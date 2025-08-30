from __future__ import annotations

import logging
from typing import Any, Dict, Optional

import httpx
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

from app.core.config import get_settings

logger = logging.getLogger(__name__)


def _retry_decorator():
    settings = get_settings()
    return retry(
        reraise=True,
        stop=stop_after_attempt(settings.max_retries),
        wait=wait_exponential(multiplier=0.5, min=0.5, max=5),
        retry=retry_if_exception_type(httpx.HTTPError),
    )


@_retry_decorator()
async def async_request(
    method: str,
    url: str,
    *,
    headers: Optional[Dict[str, str]] = None,
    params: Optional[Dict[str, Any]] = None,
    json: Optional[Any] = None,
    auth: Optional[httpx.Auth] = None,
) -> httpx.Response:
    settings = get_settings()
    timeout = httpx.Timeout(settings.request_timeout)
    async with httpx.AsyncClient(timeout=timeout) as client:
        logger.debug("HTTP %s %s params=%s", method, url, params)
        resp = await client.request(
            method=method,
            url=url,
            headers=headers,
            params=params,
            json=json,
            auth=auth,
        )
        resp.raise_for_status()
        return resp

