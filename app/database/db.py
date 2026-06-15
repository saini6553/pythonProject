from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://postgres:Saini%406553@localhost:5432/AI_Project"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Dependency (THIS WAS MISSING)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()