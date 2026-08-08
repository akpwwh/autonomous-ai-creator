from sqlalchemy import create_engine, Column, String, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime, timezone


# SQLite database
DATABASE_URL = "sqlite:///./autonomous_ai.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


# Agent table
class Agent(Base):
    __tablename__ = "agents"

    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    domain = Column(String, nullable=False)
    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )

class Post(Base):
    __tablename__ = "posts"

    id = Column(String, primary_key=True)
    agent_id = Column(String, nullable=False)
    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )
    text = Column(String, nullable=False)
    rationale = Column(String, nullable=False)
    sources = Column(String, nullable=False)

class TopicMemory(Base):
    __tablename__ = "topic_memory"

    id = Column(String, primary_key=True)
    agent_id = Column(String, nullable=False)
    topic_title = Column(String, nullable=False)
    topic_url = Column(String, nullable=False)
    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )
    
# Create tables
Base.metadata.create_all(bind=engine)