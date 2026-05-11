from fastapi import APIRouter 
from datetime import datetime 
from src.config import settings 

router = APIRouter( 
    prefix="/system", 
    tags=["System"]  # Группа в Swagger UI
) 

@router.get("/health") 
async def health_check(): 
    """ 
    Проверка работоспособности сервиса     
    Returns: 
        dict: Статус сервиса и время проверки 
    """ 
    return { 
        "status": "healthy", 
        "project": settings.PROJECT_NAME, 
        "version": settings.VERSION, 
        "timestamp": datetime.now().isoformat() 
    } 

@router.get("/info") 
async def system_info(): 
    """ 
    Информация о системе 
    Returns: 
        dict: Детальная информация о проекте 
    """ 
    return { 
        "project_name": settings.PROJECT_NAME, 
        "version": settings.VERSION, 
        "debug_mode": settings.DEBUG, 
        "description": "UniMarket - платформа для студенческой торговли", 
        "documentation": "/docs", 
        "endpoints": { 
            "health": "/system/health", 
            "info": "/system/info"        
        }    
    }