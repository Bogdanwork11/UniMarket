import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI
from src.config import settings
from src.routers import system, demo

# Описания для тегов (ШАГ 6)
tags_metadata = [
    {
        "name": "System",
        "description": "Системные endpoints для мониторинга и проверки работоспособности сервиса"
    },
    {
        "name": "Demo",
        "description": "Демонстрационные endpoints для изучения возможностей FastAPI"
    }
]

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="""
    ## UniMarket API
    Платформа для покупки и продажи товаров между студентами университета.
    
    ### Возможности:
    * **Товары**: Создание, поиск, фильтрация товаров
    * **Пользователи**: Регистрация и управление профилями
    * **Категории**: Организация товаров по категориям
    * **Поиск**: Мощный поиск с фильтрами
    
    ### Технологии:
    * FastAPI
    * SQLAlchemy
    * PostgreSQL
    """,
    openapi_tags=tags_metadata,
    docs_url="/docs",
    redoc_url="/redoc",
    contact={
        "name": "UniMarket Team",
        "email": "support@unimarket.edu"
    },
    license_info={
        "name": "MIT"
    }
)

app.include_router(system.router)
app.include_router(demo.router)

@app.get("/", tags=["Root"])
async def root():
    """Корневой endpoint - приветствие и навигация"""
    return {
        "message": "Добро пожаловать в UniMarket API!",
        "version": settings.VERSION,
        "documentation": {
            "swagger": "/docs",
            "redoc": "/redoc"
        },
        "endpoints": {
            "system": "/system/health",
            "demo": "/demo"
        }
    }

@app.get("/about", tags=["Root"])
async def about():
    return {
        "project": settings.PROJECT_NAME,
        "description": "Студенческий маркетплейс",
        "author": "Богдан Косьяненко"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)