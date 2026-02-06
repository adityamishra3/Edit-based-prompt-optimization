from sqlalchemy import create_engine, ForeignKey, Column, Integer, String, Text, CHAR
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

DATABASE_URL = "sqlite:///mydb.db"
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
def get_db():
    """
    Dependency function to get a database session.
    Uses SQLAlchemy's sessionmaker to create a new session for each request.
    """
    session = Session(bind=engine.connect())
    try:
        yield session
    finally:
        session.close()