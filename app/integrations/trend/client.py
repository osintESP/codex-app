from __future__ import annotations

import logging
from typing import Any, Dict

from app.core.http import async_request

logger = logging.getLogger(__name__)


class TrendVisionOneClient:
    """Cliente mínimo para Trend Vision One.

    Nota: Los endpoints específicos pueden variar. Ajusta `ALERTS_PATH`
    a tu versión/tenant. Este es un ejemplo razonable.
    """

    ALERTS_PATH = "/v3.0/workbench/alerts"

    def __init__(self, *, base_url: str, api_key: str) -> None:
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key

    async def get_alerts(self, *, limit: int = 10) -> Dict[str, Any]:
        url = f"{self.base_url}{self.ALERTS_PATH}"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        params = {"limit": limit}
        resp = await async_request("GET", url, headers=headers, params=params)
        try:
            return resp.json()
        except Exception:
            # Devuelve texto crudo si no es JSON
            return {"raw": resp.text}

