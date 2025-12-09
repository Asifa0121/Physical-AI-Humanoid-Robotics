from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from contextlib import asynccontextmanager

from .database.connection import engine, Base, get_db
from .api import chatbot_api, auth_api, profile_api, translation_api # Import translation_api

# Initialize database
def create_db_tables():
    Base.metadata.create_all(bind=engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup event
    create_db_tables()
    yield
    # Shutdown event (optional)

app = FastAPI(lifespan=lifespan)

# Include API routers
app.include_router(chatbot_api.router, prefix="/chatbot", tags=["Chatbot"])
app.include_router(auth_api.router, prefix="/auth", tags=["Authentication & Profile"])
app.include_router(profile_api.router, prefix="/profile", tags=["Authentication & Profile"])
app.include_router(translation_api.router, prefix="/translate", tags=["Translation"]) # Include translation_api router

@app.get("/")
async def root():
    return {"message": "Welcome to the Physical AI & Humanoid Robotics Book API"}

# Example of how to use DB dependency in a router (for future reference)
# @app.get("/items/")
# async def read_items(db: Session = Depends(get_db)):
#     # Use db session here
#     return {"message": "Items endpoint"}
