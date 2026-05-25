from fastapi import APIRouter

from app.api.v1.agent_routes import router as agent_router
from app.api.v1.command_routes import router as command_router
from app.api.v1.log_routes import router as log_router

api_router = APIRouter()
api_router.include_router(command_router)
api_router.include_router(agent_router)
api_router.include_router(log_router)
