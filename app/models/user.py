from datetime import datetime 
from sqlalchemy import String , DateTime , func
from sqlalchemy.orm import Mapped , mapped_column

from app.database.base import Base


class User(Base):
  __tablename__ = "users"

  id : Mapped[int] = mapped_column(primary_key=True,index=True)
  username : Mapped[str] = mapped_column(String(50),nullable = False , unique= True)
  first_name : Mapped[str] = mapped_column(String(50),nullable=False)
  last_name : Mapped[str] = mapped_column(String(50),nullable=False)
  is_active : Mapped[bool] = mapped_column(default = True)
  password_hash : Mapped[str] = mapped_column(String(255),nullable=False)
  creted_at : Mapped[datetime] = mapped_column(DateTime(timezone=True) , server_default=func.now(),nullable = False) 

