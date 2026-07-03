from datetime import datetime
from sqlalchemy import String, Float, DateTime, Integer
from sqlalchemy.orm import Mapped, mapped_column
from pydantic import BaseModel
from app.database import Base
class Rate(Base):
    id: Mapped[str] = mapped_column(String, primary_key=True, index=True)
    userId: Mapped[str] = mapped_column(String, nullable=False)
    type: Mapped[str] = mapped_column(String, nullable=False)
    fromLocation: Mapped[str] = mapped_column(String, nullable=False)
    toLocation: Mapped[str] = mapped_column(String, nullable=False)
    validFrom: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    validFrom: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    price: Mapped[float] = mapped_column(Float, nullable=False)
    currency: Mapped[str] = mapped_column(String, nullable=False)
    transitDays: Mapped[int] = mapped_column(Integer, nullable=False)

rate = Rate()