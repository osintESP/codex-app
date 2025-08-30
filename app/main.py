from fastapi import FastAPI

from app.api.routes.health import router as health_router
from app.api.routes.trend import router as trend_router
from app.api.routes.qualys import router as qualys_router
from app.core.config import get_settings
from app.core.logging import setup_logging


def create_app() -> FastAPI:
    settings = get_settings()
    setup_logging(settings.log_level)
    application = FastAPI(title=settings.app_name)

    application.include_router(health_router)
    application.include_router(trend_router, prefix="/integrations/trend", tags=["trend"])
    application.include_router(qualys_router, prefix="/integrations/qualys", tags=["qualys"])

    return application


app = create_app()

