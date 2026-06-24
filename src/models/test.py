from sqlalchemy import Column, String, DateTime;
from src.config.db import Base;
from datetime import datetime;
import uuid;

class Test(Base):

    __tablename__ = "test";

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()));

    data = Column(String, unique=True, nullable=False, index=True);

    created = Column(DateTime, default=datetime.utcnow);