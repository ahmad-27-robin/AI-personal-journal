from fastapi import APIRouter
from app.api.v1.folders import router as folders_router
from app.api.v1.entries import router as entries_router
from app.api.v1.auth import router as auth_router
api_router = APIRouter()
api_router.include_router(folders_router)
api_router.include_router(entries_router)
api_router.include_router(auth_router)



