from app.database.base import Base
from app.database.sessions import engine

from app.models.user import User


def create_tables():
  Base.metadata.create_all(bind=engine)
  print("Database tables created sucessfully ")



if __name__ == "__main__":
  create_tables()