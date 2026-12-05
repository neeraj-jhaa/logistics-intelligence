from sqlalchemy import text
from app.database.connection import engine

with engine.connect() as connection:
    result = connection.execute(text("SELECT 1")).scalar()
    print("Database connection:", "SUCCESS" if result == 1 else "FAILED")
