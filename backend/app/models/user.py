from sqlalchemy import String , DateTime  , func , Boolean
from sqlalchemy.orm import Mapped , mapped_column
from app.db.base import Base
from datetime import datetime


class User(Base):
    __tablename__="users"

    id : Mapped[int] = mapped_column(
        primary_key=True
    )

    email: Mapped[str]= mapped_column(
        String(200),
        nullable=False,
        unique=True,
        index=True #creates an index to fastly find users by email 
    )

    hash_pas : Mapped[str]=mapped_column(
        String(200),
        nullable=False
    )

    is_active : Mapped[bool]=mapped_column(
        Boolean,
        default=True,
    )

    created_at: Mapped[datetime]= mapped_column(
        DateTime(timezone=True),
        server_default= func.now(),
        nullable=False
    )