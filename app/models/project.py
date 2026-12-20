from datetime import datetime

from sqlalchemy import DateTime , ForeignKey , String , Text , func
from sqlalchemy.orm import Mapped , mapped_column , relationship
from app.database.base import Base

class Project(Base):
  __tablename__ = "projects"

  id : Mapped[int] = mapped_column(primary_key=True , index = True)

  name: Mapped[str] = mapped_column(String(100),nullable=False)
  description: Mapped[str | None] = mapped_column(Text ,nullable = False)
  owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"),nullable=False)
  created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True),server_default=func.now(),nullable = False)

  #Relationship with the User

  owner:Mapped["User"] = relationship(back_populates="owned_projects")
