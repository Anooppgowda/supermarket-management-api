import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import declarative_base, sessionmaker


# --------------------------------------------------
# Load .env from project root
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / ".env"

load_dotenv(ENV_FILE)


# --------------------------------------------------
# Database configuration
# --------------------------------------------------

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_NAME = os.getenv("DB_NAME")


# --------------------------------------------------
# Validate configuration
# --------------------------------------------------

missing_variables = []

if not DB_USER:
    missing_variables.append("DB_USER")

if not DB_PASSWORD:
    missing_variables.append("DB_PASSWORD")

if not DB_HOST:
    missing_variables.append("DB_HOST")

if not DB_NAME:
    missing_variables.append("DB_NAME")


if missing_variables:
    raise ValueError(
        f"Missing database environment variables: "
        f"{', '.join(missing_variables)}"
    )


# --------------------------------------------------
# Database URL
# --------------------------------------------------

DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME,
)


# --------------------------------------------------
# SQLAlchemy Engine
# --------------------------------------------------

engine = create_engine(
    DATABASE_URL,
    echo=True,
    pool_pre_ping=True,
)


# --------------------------------------------------
# Database Session
# --------------------------------------------------

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


# --------------------------------------------------
# Base Model
# --------------------------------------------------

Base = declarative_base()


# --------------------------------------------------
# FastAPI Database Dependency
# --------------------------------------------------

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


# --------------------------------------------------
# Initialize Database
# --------------------------------------------------

def init_db():
    Base.metadata.create_all(bind=engine)