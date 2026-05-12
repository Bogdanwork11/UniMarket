from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.routers import users, system, demo

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="UniMarket API"
)

# CORS настройка из методички
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Подключаем роутеры
app.include_router(users.router)
app.include_router(system.router)
app.include_router(demo.router)

@app.get("/")
async def root():
    return {"message": "Добро пожаловать в UniMarket!", "version": settings.app_version}