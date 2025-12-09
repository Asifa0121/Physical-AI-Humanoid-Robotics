from fastapi import APIRouter, Depends, HTTPException, status
from typing import Optional
import uuid

from sqlalchemy.orm import Session

from ..database.connection import get_db
from ..models.user_models import Profile as DBProfile, User as DBUser
from ..database.schemas import UserProfile, UserProfileUpdate
from ..services.auth_service import oauth2_scheme, decode_access_token

router = APIRouter()

async def get_current_user_id(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> uuid.UUID:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    payload = decode_access_token(token)
    if payload is None:
        raise credentials_exception
    user_email: str = payload.get("sub")
    if user_email is None:
        raise credentials_exception
    
    db_user = db.query(DBUser).filter(DBUser.email == user_email).first()
    if db_user is None:
        raise credentials_exception
    return db_user.id

@router.get("/{user_id}", response_model=UserProfile)
async def get_user_profile(
    user_id: uuid.UUID, 
    db: Session = Depends(get_db),
    current_user_id: uuid.UUID = Depends(get_current_user_id) # For authentication/authorization
):
    if user_id != current_user_id: # Basic authorization check
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to view this profile")

    db_profile = db.query(DBProfile).filter(DBProfile.user_id == user_id).first()
    if db_profile is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User profile not found")
    return UserProfile.from_orm(db_profile)

@router.put("/{user_id}", response_model=UserProfile)
async def update_user_profile(
    user_id: uuid.UUID,
    profile_update: UserProfileUpdate,
    db: Session = Depends(get_db),
    current_user_id: uuid.UUID = Depends(get_current_user_id) # For authentication/authorization
):
    if user_id != current_user_id: # Basic authorization check
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to update this profile")

    db_profile = db.query(DBProfile).filter(DBProfile.user_id == user_id).first()
    if db_profile is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User profile not found")

    for field, value in profile_update.model_dump(exclude_unset=True).items():
        setattr(db_profile, field, value)
    
    db.add(db_profile)
    db.commit()
    db.refresh(db_profile)
    return UserProfile.from_orm(db_profile)
