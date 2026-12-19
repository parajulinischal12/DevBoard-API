from datetime import datetime 
from sqlalchemy import String , DateTime , func , Boolean
from sqlalchemy.orm import Mapped , mapped_column

from app.database.base import Base


class User(Base):
  __tablename__ = "users"

  id : Mapped[int] = mapped_column(primary_key=True,index=True)
  username : Mapped[str] = mapped_column(String(50),nullable = False , unique= True)
  email : Mapped[str] = mapped_column(String(255),nullable = False,unique=True,index=True)
  first_name : Mapped[str | None] = mapped_column(String(50),nullable=True)
  last_name : Mapped[str | None] = mapped_column(String(50),nullable=True)
  is_active : Mapped[bool] = mapped_column(Boolean , nullable=True , default = True)
  password_hash : Mapped[str] = mapped_column(String(255),nullable=False)
  created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True) , server_default=func.now(),nullable = False)
  bio: Mapped[str | None] = mapped_column(String(500),nullable=True)
  phone_number: Mapped[str | None] = mapped_column(
    String(20),
    nullable=True,
    unique=True
)

