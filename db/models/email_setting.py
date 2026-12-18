import uuid
from sqlalchemy import String, Uuid
from sqlalchemy.orm import mapped_column, Mapped

from .base import Base


class EmailSettings(Base):
    __tablename__ = 'email_settings'

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True)