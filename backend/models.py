import os
import uuid
from datetime import datetime

from dotenv import load_dotenv
from sqlalchemy import (
    create_engine,
    Column,
    String,
    Text,
    Date,
    DateTime,
    Integer,
    ForeignKey
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import (
    declarative_base,
    relationship,
    sessionmaker
)
from pgvector.sqlalchemy import Vector

load_dotenv()

Base = declarative_base()

engine = create_engine(os.getenv("DATABASE_URL"))

Session = sessionmaker(bind=engine)


class Decision(Base):
    __tablename__ = "decisions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    juridiction = Column(String(10), nullable=False)

    date_decision = Column(Date)

    numero = Column(String(50), index=True)

    texte = Column(Text, nullable=False)

    source_url = Column(String(500))

    matiere = Column(String(200))

    formation = Column(String(200))

    created_at = Column(DateTime, default=datetime.utcnow)

    chunks = relationship("Chunk", back_populates="decision")


class Chunk(Base):
    __tablename__ = "chunks"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    decision_id = Column(UUID(as_uuid=True), ForeignKey("decisions.id"), index=True)

    chunk_text = Column(Text, nullable=False)

    chunk_type = Column(String(20))

    position = Column(Integer)

    embedding = Column(Vector(1024))

    decision = relationship("Decision", back_populates="chunks")
