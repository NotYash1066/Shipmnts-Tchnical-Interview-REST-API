

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from pydantic import BaseModel

from app.models import rate
from app.database import Base

class User(Base):
    id: Mapped[str] = mapped_column(String, unique=True, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[str]= mapped_column(String, nullable=False)

user = User()