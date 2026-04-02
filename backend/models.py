import os
from dotenv import load_dotenv
load_dotenv()

from sqlalchemy import Column, String, Boolean, DateTime, Text, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import uuid
from datetime import datetime, timezone

Base = declarative_base()

class Letter(Base):
    __tablename__ = "letters"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    is_public = Column(Boolean, default=False)
    deliver_on = Column(DateTime, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    is_sent = Column(Boolean, default=False)

# Database setup
# DATABASE_URL = os.getenv("DATABASE_URL")
DATABASE_URL = "sqlite:///./letters.db"
if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
else:
    engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

def init_db():
    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# **What this is doing — quickly:**
# ```
# Letter table has:
# id          → unique ID for each letter
# email       → where to deliver
# content     → the actual letter
# is_public   → show on public feed or not
# deliver_on  → the date to send it
# is_sent     → has it been delivered yet