import os
from collections.abc import Generator
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import Session , sessionmaker

load_dotenv()


# import the db url , give it to engine , make a session , make a funciton for session

DATABASE_URL= os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL not configured")

engine= create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

session_local= sessionmaker(
    bind=engine,
    autoflush=False,
)


def get_db()-> Generator[Session , None , None]:
    db= session_local()

    try:
        yield db
    finally:
        db.close()