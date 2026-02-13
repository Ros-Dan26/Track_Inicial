from fastapi import FastAPI
from app.config import get_settings
from app.routers import health
 
settings = get_settings()
 
def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.app_name,
        version=settings.version,
        debug=settings.debug,
    )
 
    app.include_router(health.router)
 
    return app
 
app = create_app()