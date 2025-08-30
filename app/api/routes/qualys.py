from fastapi import APIRouter, HTTPException, Query

from app.integrations.qualys.client import QualysClient
from app.core.config import get_settings

router = APIRouter()


@router.get("/hosts")
async def list_qualys_hosts(limit: int = Query(10, ge=1, le=100)) -> dict:
    settings = get_settings()
    if not (settings.qualys_base_url and settings.qualys_username and settings.qualys_password):
        raise HTTPException(status_code=503, detail="Qualys no está configurado")
    client = QualysClient(
        base_url=settings.qualys_base_url,
        username=settings.qualys_username,
        password=settings.qualys_password,
    )
    data = await client.list_hosts(limit=limit)
    return {"source": "qualys", "data": data}

