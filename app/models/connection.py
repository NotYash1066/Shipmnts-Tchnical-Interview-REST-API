
from datetime import datetime
from sqlalchemy import Integer, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from pydantic import BaseModel
from app.database import Base

class Connection(Base):
    id: Mapped[str] = mapped_column(String, primary_key=True, index=True)
    fromUserId: Mapped[str] = mapped_column(String, nullable=False)
    toUserId: Mapped[str]|None = mapped_column(String, nullable=True)
    status: Mapped[str] | None = mapped_column(String, nullable=True)
    createdAt: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    acceptedAAt: Mapped[datetime] | None = mapped_column(DateTime, nullable=True)
    rejectedAt: Mapped[datetime] | None = mapped_column(DateTime, nullable=False)

connection = Connection()