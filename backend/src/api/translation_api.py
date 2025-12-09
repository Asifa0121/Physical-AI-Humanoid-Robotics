from fastapi import APIRouter, Depends, HTTPException, status
from typing import Optional
import uuid

from sqlalchemy.orm import Session

from ..database.connection import get_db
from ..services.translation_service import translate_chapter_content
from ..services.auth_service import oauth2_scheme, decode_access_token # Assuming authenticated users for translation

router = APIRouter()

# Dependency to get current user ID (reused from profile_api)
async def get_current_user_id_for_translation(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> uuid.UUID:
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
    
    # In a real app, you'd fetch the user from the DB using email and return user.id
    # For now, we'll assume the user ID is somehow derivable or passed
    # This is a mock:
    # return uuid.uuid4() # Return a dummy UUID

    # For a real implementation, you would look up the user in the database
    # and return their actual UUID.
    from ..models.user_models import User as DBUser
    db_user = db.query(DBUser).filter(DBUser.email == user_email).first()
    if db_user is None:
        raise credentials_exception
    return db_user.id


@router.post("/chapter/{chapter_id}", status_code=status.HTTP_200_OK)
async def translate_chapter(
    chapter_id: str,
    target_language: str = "ur", # Default to Urdu as per spec
    current_user_id: uuid.UUID = Depends(get_current_user_id_for_translation) # Authenticated access
):
    try:
        translated_content = await translate_chapter_content(chapter_id, target_language)
        if translated_content is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Chapter not found or translation failed")
        return {"translated_content": translated_content, "language": target_language}
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Translation failed: {e}")
