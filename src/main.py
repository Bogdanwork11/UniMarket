from fastapi import FastAPI
from src.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="Платформа для покупки и продажи товаров между студентами",
    docs_url="/docs",
    redoc_url="/redoc"
)

@app.get("/")
async def root():
    return {
        "message": "Добро пожаловать в UniMarket!",
        "version": settings.VERSION,
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "project": settings.PROJECT_NAME
    }

# ДОМАШНЕЕ ЗАДАНИЕ
@app.get("/about")
async def about():
    return {
        "project": settings.PROJECT_NAME,
        "description": "Студенческий маркетплейс",
        "author": "Богдан Косьяненко"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "src.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )