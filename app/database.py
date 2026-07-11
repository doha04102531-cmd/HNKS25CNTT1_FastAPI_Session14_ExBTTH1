from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DB_URL = "mysql+pymysql://root:dat31082007@localhost:3306/bai1ss14"

engine = create_engine(DB_URL)

SessionLocal = sessionmaker(
    autoflush=False,
    bind=engine,
    expire_on_commit=False,
    autocommit=False
)

Base = declarative_base()

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()