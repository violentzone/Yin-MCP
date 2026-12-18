import uuid
from sqlalchemy import Integer, String, Boolean, Uuid
from sqlalchemy.orm import mapped_column, Mapped

from .base import Base

class Scheduler(Base):
    __tablename__ = 'scheduler'
    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True)
    schedule_name: Mapped[String] = mapped_column(String(20))
    active: Mapped[bool] = mapped_column(Boolean, default=False)