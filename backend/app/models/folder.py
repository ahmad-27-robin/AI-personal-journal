from datetime import datetime
from sqlalchemy import DateTime, String , func
from typing import TYPE_CHECKING
from sqlalchemy.orm import Mapped , mapped_column , relationship
from app.db.base import Base

if TYPE_CHECKING:
    from app.models.entries import Entry

class Folder(Base):
    __tablename__ = "folders"

    id:Mapped[int]=mapped_column(primary_key=True)
    name:Mapped[str]=mapped_column(String(100), nullable=False)
    color:Mapped[str]=mapped_column(String(7), nullable=False ,default="#2563EB")
    created_at:Mapped[datetime]=mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    entries:Mapped[list["Entry"]]=relationship(
        back_populates="folder",
        cascade="all,delete-orphan"
    )
    
    