from sqlalchemy import text
from app.database.connection import engine

print("Connecting to Render PostgreSQL...")

try:
    with engine.connect() as conn:
        print("\nCONNECTION SUCCESSFUL")

        result = conn.execute(text("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public'
            ORDER BY table_name;
        """))

        tables = [row[0] for row in result]

        print("\nDATABASE TABLES:")
        for table in tables:
            print(f" - {table}")

        expected = {
            "vendors",
            "purchase_orders",
            "invoices",
            "shipments",
            "shipment_events",
            "documents",
            "delivery_challans",
            "goods_receipts",
            "alembic_version"
        }

        missing = expected - set(tables)

        if not missing:
            print("\nSUCCESS: All expected tables exist.")
        else:
            print("\nMISSING TABLES:")
            for table in sorted(missing):
                print(f" - {table}")

except Exception as error:
    print("\nDATABASE CONNECTION FAILED")
    print(type(error).__name__)
    print(error)

finally:
    engine.dispose()
