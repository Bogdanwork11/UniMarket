from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.crud import user as crud_user
from app.schemas import UserCreate, UserUpdate, UserResponse, UserListResponse
from app.dependencies import get_current_user, get_current_active_admin
from app.models.user import User

# ОБЯЗАТЕЛЬНО: переменная должна называться router
router = APIRouter(
    prefix="/users",
    tags=["users"]
)

@router.get("/", response_model=UserListResponse)
def list_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    if limit > 100:
        limit = 100
    users = crud_user.get_users(db, skip=skip, limit=limit)
    total = crud_user.count_users(db)
    return UserListResponse(users=users, total=total, skip=skip, limit=limit)

@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = crud_user.get_user_by_id(db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail=f"User with id {user_id} not found")
    return user

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user_in: UserCreate, db: Session = Depends(get_db)):
    if crud_user.get_user_by_email(db, email=user_in.email):
        raise HTTPException(status_code=400, detail="Email already registered")
    if crud_user.get_user_by_username(db, username=user_in.username):
        raise HTTPException(status_code=400, detail="Username already taken")
    
    password_hash = f"temp_hash_{user_in.password}"
    return crud_user.create_user(db, email=user_in.email, username=user_in.username, password_hash=password_hash)

@router.get("/me", response_model=UserResponse)
def get_my_profile(current_user: User = Depends(get_current_user)):
    return current_user

@router.get("/search/", response_model=List[UserResponse])
def search_users(q: str, limit: int = 20, db: Session = Depends(get_db)):
    if len(q) < 2:
        raise HTTPException(400, "Search query must be at least 2 characters")
    return crud_user.search_users(db, query=q, limit=limit)