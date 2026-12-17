from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from snapp_shop.api.endpoints import snapp_market_routes
from demo import seed
from db import client


@asynccontextmanager
async def lifespan(app):
    try:
        seed()
        yield
    finally:
        client.close()


app = FastAPI(title="Torobot catalogue", lifespan=lifespan)
app.include_router(snapp_market_routes, prefix="/api/v1")
dist = Path(__file__).resolve().parents[2] / "frontend" / "dist"
if dist.is_dir():
    app.mount("/", StaticFiles(directory=dist, html=True))
