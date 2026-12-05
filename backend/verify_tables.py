from sqlalchemy import text
from app.database.connection import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public'
            ORDER BY table_name;
        """))

        print("\nDATABASE TABLES:\n")

        for row in result:
            print(row[0])

        print("\nDATABASE VERIFICATION SUCCESSFUL")

except Exception as error:
    print("\nDATABASE VERIFICATION FAILED")
    print(error)
