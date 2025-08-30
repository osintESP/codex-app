from __future__ import annotations

import logging
from typing import Any, Dict

import httpx

from app.core.http import async_request

logger = logging.getLogger(__name__)


class QualysClient:
    """Cliente mínimo para Qualys.

    Muchos endpoints devuelven XML; este ejemplo intenta JSON y,
    si no, retorna texto crudo en `raw`.
    """

    HOSTS_PATH = "/api/2.0/fo/asset/host/"

    def __init__(self, *, base_url: str, username: str, password: str) -> None:
        self.base_url = base_url.rstrip("/")
        self.auth = httpx.BasicAuth(username, password)

    async def list_hosts(self, *, limit: int = 10) -> Dict[str, Any]:
        url = f"{self.base_url}{self.HOSTS_PATH}"
        params = {"action": "list", "truncation_limit": str(limit), "output_format": "json"}
        headers = {"X-Requested-With": "FastAPI-Client"}
        resp = await async_request("GET", url, headers=headers, params=params, auth=self.auth)
        try:
            return resp.json()
        except Exception:
            return {"raw": resp.text}

