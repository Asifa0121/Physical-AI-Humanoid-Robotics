from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if DATABASE_URL is None:
    raise ValueError("DATABASE_URL environment variable not set")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    """
    Initializes the database by creating all tables defined in Base.
    This should be called once when the application starts.
    """
    # Import all models here so that Base can register them
    from ..models.user_models import Base as UserBase
    from ..models.chat_models import Base as ChatBase
    # Combine bases or ensure all models inherit from the same Base
    # For simplicity, assuming a single declarative_base is used across all models
    Base.metadata.create_all(bind=engine)
