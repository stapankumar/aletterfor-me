import logging
import os
from datetime import datetime, timezone, timedelta
from fastapi import FastAPI, Depends, HTTPException
from contextlib import asynccontextmanager  
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr
from dotenv import load_dotenv
from models import init_db, get_db, Letter
from scheduler import start_scheduler

load_dotenv()

# Logging setup
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
    handlers=[
        logging.FileHandler("../logs/app.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    start_scheduler()
    logger.info("aletterfor.me started")
    yield

app = FastAPI(title="aletterfor.me", version="1.0.0", lifespan=lifespan)

# CORS — allows frontend to talk to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request model
class LetterRequest(BaseModel):
    email: EmailStr
    content: str
    deliver_in_days: int  # 90, 180, 365, or custom
    is_public: bool = False

@app.get("/")
def root():
    return {"message": "aletterfor.me is alive 💌"}

@app.post("/letters")
def create_letter(request: LetterRequest, db: Session = Depends(get_db)):
    if len(request.content.strip()) < 10:
        raise HTTPException(status_code=400, detail="Letter is too short")

    if request.deliver_in_days < 1:
        raise HTTPException(status_code=400, detail="Deliver days must be at least 1")

    deliver_on = datetime.now(timezone.utc) + timedelta(days=request.deliver_in_days)

    letter = Letter(
        email=request.email,
        content=request.content,
        is_public=request.is_public,
        deliver_on=deliver_on
    )
    db.add(letter)
    db.commit()
    db.refresh(letter)

    logger.info(f"New letter created | id: {letter.id} | deliver_on: {deliver_on}")

    return {
        "message": "Your letter is sealed 💌 We'll deliver it on time.",
        "deliver_on": deliver_on.strftime("%B %d, %Y")
    }

@app.get("/letters/public")
def get_public_letters(db: Session = Depends(get_db)):
    letters = db.query(Letter).filter(
        Letter.is_public == True,
        Letter.is_sent == True
    ).order_by(Letter.created_at.desc()).limit(20).all()

    return [
        {
            "content": letter.content,
            "created_at": letter.created_at.strftime("%B %d, %Y")
        }
        for letter in letters
    ]


# **What this does:**

# GET  /              → health check
# POST /letters       → create a new letter
# GET  /letters/public → browse public letters (only delivered ones)