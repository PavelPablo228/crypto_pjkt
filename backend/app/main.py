from fastapi import FastAPI
from app.api.v1 import health
from app.api.v1 import prices
from app.core.logger import logger
from app.api.v1 import auth, dashboard, prices
from prometheus_client import make_asgi_app
from starlette.middleware import Middleware
from starlette.middleware.base import BaseHTTPMiddleware


app = FastAPI(
    title="Crypto Tracker API",
    description="Track cryptocurrency prices in real time",
    version="0.1.0"
)

metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)

app.include_router(health.router, prefix="/api/v1")
app.include_router(prices.router, prefix="/api/v1")
app.include_router(auth.router, prefix="/api/v1/auth")
app.include_router(dashboard.router, prefix="/api/v1")

@app.on_event("startup")
async def startup_event():
    logger.info("Starting Crypto Tracker Backend...")

@app.on_event("shutdown")
async def shutdown_event():
    logger.info("Shutting down...")
