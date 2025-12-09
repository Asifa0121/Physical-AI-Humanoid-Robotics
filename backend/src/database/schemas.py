from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
import uuid

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str
    skill_level: str
    hardware_setup: Optional[str] = None
    ros_experience: bool = False
    has_jetson: bool = False

class User(UserBase):
    id: uuid.UUID
    created_at: datetime
    last_login: datetime

    class Config:
        from_attributes = True

class UserProfileBase(BaseModel):
    skill_level: str
    hardware_setup: Optional[str] = None
    ros_experience: bool = False
    has_jetson: bool = False

class UserProfileCreate(UserProfileBase):
    user_id: uuid.UUID

class UserProfileUpdate(UserProfileBase):
    pass

class UserProfile(UserProfileBase):
    id: uuid.UUID
    user_id: uuid.UUID

    class Config:
        from_attributes = True
