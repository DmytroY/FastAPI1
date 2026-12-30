from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

sqlite_file_name = "notes.db"
DATABASE_URL = f"sqlite:///./{sqlite_file_name}"
# DATABASE_URL = "sqlite:///./notes.db"
connect_args = {"check_same_thread": False}
engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

class Base(DeclarativeBase): pass

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

