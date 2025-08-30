from typing import Optional

from fastapi import APIRouter, HTTPException, Query

from app.integrations.trend.client import TrendVisionOneClient
from app.core.config import get_settings

router = APIRouter()


@router.get("/alerts")
async def get_trend_alerts(limit: int = Query(10, ge=1, le=100)) -> dict:
    settings = get_settings()
    if not settings.tvo_base_url or not settings.tvo_api_key:
        raise HTTPException(status_code=503, detail="Trend Vision One no está configurado")
    client = TrendVisionOneClient(
        base_url=settings.tvo_base_url,
        api_key=settings.tvo_api_key,
    )
    data = await client.get_alerts(limit=limit)
    return {"source": "trend-vision-one", "data": data}

