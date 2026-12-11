from datetime import datetime
from app.db.base import Base
from sqlalchemy.orm import Mapped , mapped_column ,relationship
from sqlalchemy import String, DateTime , ForeignKey, func, Text


class Entry(Base):
    __tablename__="entries"

    id :Mapped[int]=mapped_column(primary_key=True , nullable=False)

    folder_id:Mapped[int]=mapped_column(
        ForeignKey("folders.id" , ondelete="CASCADE"), nullable=False
    )

    title:Mapped[str]=mapped_column(
        String(300), nullable=False
    )

    content:Mapped[str]=mapped_column(Text,nullable=False)

    created_at:Mapped[datetime]=mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),

        nullable=False

    )

    updated_at:Mapped[datetime]=mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    folder:Mapped["Folder"]=relationship(
        back_populates="entries"
    )