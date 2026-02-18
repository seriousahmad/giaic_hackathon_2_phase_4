from fastapi import APIRouter
from app.api.v1 import auth, todos, users
from app.api import chat_routes


api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(todos.router, prefix="/todos", tags=["todos"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(chat_routes.router, tags=["chat"])