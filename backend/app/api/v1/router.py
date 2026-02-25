from fastapi import APIRouter

from app.api.v1 import actions, auth, brief, finance, preferences

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(brief.router)
api_router.include_router(preferences.router)
api_router.include_router(finance.router)
api_router.include_router(actions.router)
