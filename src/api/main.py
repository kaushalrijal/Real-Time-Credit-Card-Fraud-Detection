from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from src.config.settings import get_settings
from src.api.routes.health_router import router as health_router
from src.api.routes.predict_router import router as predict_router

settings = get_settings()

def create_app() -> FastAPI:
    app = FastAPI(title=settings.app.name, debug=settings.app.debug)

    app.add_middleware(
        CORSMiddleware,
        allow_origins = ["*"] if settings.app.environment == "local" else [],
        allow_headers = ["*"],
        allow_methods = ["*"]
    )

    app.include_router(health_router, prefix="/api/v1")
    app.include_router(predict_router, prefix="/api/v1")

    return app

app = create_app()


@app.get("/")
def get_home():
    """Home API"""
    return JSONResponse(status_code=200, content={"message":"Api working fine. To use docs, go to /docs"})