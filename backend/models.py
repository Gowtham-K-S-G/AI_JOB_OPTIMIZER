from sqlalchemy import Column, Integer, String, Text
from database import Base
from pgvector.sqlalchemy import Vector


class Resume(Base):
    __tablename__ = "resumes"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    content = Column(Text)
    embedding = Column(Text)  # store embedding as JSON string



class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    email = Column(String(100), unique=True, index=True)
    password = Column(String(100))


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200))
    company = Column(String(200))
    description = Column(Text)

class SavedJob(Base):
    
    __tablename__ = "saved_jobs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    job_title = Column(String(200))
    company = Column(String(200))
    match_percentage = Column(Integer)
