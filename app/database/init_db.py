from sqlalchemy import inspect, text

from app.database.base import Base
from app.database.sessions import engine

from app.models.user import User


def create_tables():
  Base.metadata.create_all(bind=engine)
  upgrade_users_table()
  print("Database tables created successfully")


def upgrade_users_table():
  inspector = inspect(engine)
  if "users" not in inspector.get_table_names():
    return

  columns = {
    column["name"]: column
    for column in inspector.get_columns("users")
  }

  with engine.begin() as connection:
    if "creted_at" in columns and "created_at" not in columns:
      connection.execute(text(
        "ALTER TABLE users RENAME COLUMN creted_at TO created_at"
      ))

    if "email" not in columns:
      connection.execute(text(
        "ALTER TABLE users ADD COLUMN email VARCHAR(255)"
      ))
      connection.execute(text(
        "UPDATE users "
        "SET email = 'legacy-' || id::text || '@example.invalid' "
        "WHERE email IS NULL"
      ))
      connection.execute(text(
        "ALTER TABLE users ALTER COLUMN email SET NOT NULL"
      ))
      connection.execute(text(
        "CREATE UNIQUE INDEX IF NOT EXISTS ix_users_email "
        "ON users (email)"
      ))

    if "first_name" not in columns:
      connection.execute(text(
        "ALTER TABLE users ADD COLUMN first_name VARCHAR(50)"
      ))

    if "last_name" not in columns:
      connection.execute(text(
        "ALTER TABLE users ADD COLUMN last_name VARCHAR(50)"
      ))

    if "is_active" not in columns:
      connection.execute(text(
        "ALTER TABLE users "
        "ADD COLUMN is_active BOOLEAN DEFAULT true"
      ))
      connection.execute(text(
        "UPDATE users SET is_active = true WHERE is_active IS NULL"
      ))



if __name__ == "__main__":
  create_tables()