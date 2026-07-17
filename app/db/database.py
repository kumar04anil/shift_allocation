from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = (
    "postgresql+psycopg2://shift_user:StrongPassword123!@localhost:5432/shift_allocation"
)

engine = create_engine(
    DATABASE_URL,
    echo=True,          # Set False in production
    future=True,
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False,
)