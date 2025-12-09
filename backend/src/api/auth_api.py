from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel
from typing import Optional
import uuid
from datetime import datetime, timedelta

from sqlalchemy.orm import Session

from ..database.connection import get_db
from ..models.user_models import User as DBUser, Profile as DBProfile
from ..database.schemas import UserCreate, UserProfile, UserProfileUpdate
from ..services.auth_service import get_password_hash, verify_password, create_access_token

router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")

class Token(BaseModel):
    access_token: str
    token_type: str

class UserResponse(BaseModel):
    id: uuid.UUID
    email: str
    created_at: datetime
    last_login: datetime
    profile: Optional[UserProfile] = None

    class Config:
        from_attributes = True

@router.post("/signup", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def signup_user(user_in: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(DBUser).filter(DBUser.email == user_in.email).first()
    if db_user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")

    hashed_password = get_password_hash(user_in.password)
    
    new_user = DBUser(email=user_in.email, password_hash=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    new_profile = DBProfile(
        user_id=new_user.id,
        skill_level=user_in.skill_level,
        hardware_setup=user_in.hardware_setup,
        ros_experience=user_in.ros_experience,
        has_jetson=user_in.has_jetson
    )
    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)

    return UserResponse.from_orm(new_user)

@router.post("/token", response_model=Token)
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(DBUser).filter(DBUser.email == form_data.username).first()
    if not user or not verify_password(form_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=30) # From .env.example
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    user.last_login = datetime.utcnow()
    db.commit()
    return {"access_token": access_token, "token_type": "bearer"}
