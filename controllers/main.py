from fastapi import APIRouter

from controllers.llm.llm import router

api_router = APIRouter()
api_router.include_router(router)