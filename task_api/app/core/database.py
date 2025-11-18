# Conexión a SQLite con SQLAlchemy
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import settings

connect_args = {}

if settings.database_url.startswith("sqlite"):
    connect_args={"check_same_thread": False}   # necesario para SQLite en single-thread

engine = create_engine(
   settings.database_url,
   connect_args=connect_args,
   pool_pre_ping=True,
   pool_recycle=300,
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()