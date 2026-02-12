from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

router = APIRouter(prefix="/users", tags=["users"])

# Pydantic models for request/response
class UserRequest(BaseModel):
    email: str

class UserResponse(BaseModel):
    user_id: str
    email: str
    has_active_rental: bool

    class Config:
        from_attributes = True


# Dependency injection (will be set by main.py)
user_controller = None


@router.post("", response_model=UserResponse, status_code=201)
def register_user(user_data: UserRequest):
    """Register a new user to the bike-sharing service"""
    try:
        user = user_controller.register_user_flow(user_data.email)
        return UserResponse(
            user_id=user.user_id,
            email=user.email,
            has_active_rental=user.has_active_rental
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: str):
    """Get user details by ID"""
    try:
        user = user_controller.find_user(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return UserResponse(
            user_id=user.user_id,
            email=user.email,
            has_active_rental=user.has_active_rental
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
