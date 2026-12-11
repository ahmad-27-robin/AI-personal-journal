from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.v1.router import api_router




@asynccontextmanager
async def lifespan(app: FastAPI):
    yield


app = FastAPI(
    title="Personal Journal AI API",
    version="0.1.0",
    description="Backend API for a personal journal with an AI assistant.",
    lifespan=lifespan,
)

app.include_router(api_router, prefix="/api/v1")


@app.get("/health", tags=["System"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}