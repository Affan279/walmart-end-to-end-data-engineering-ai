
import psycopg

DATABASE_URL = "postgresql://neondb_owner:npg_MsPNo9aHdp5B@ep-quiet-credit-bi75jyiu-pooler.c-5.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

try:
    with psycopg.connect(
        DATABASE_URL,
        connect_timeout=15
    ) as conn:

        with conn.cursor() as cur:

            cur.execute("""
                CREATE TABLE IF NOT EXISTS employees (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100),
                    salary INTEGER,
                    department VARCHAR(100)
                );
            """)

            print("Employee table created!")

            cur.execute("SELECT current_database();")
            print("Database:", cur.fetchone()[0])

except Exception as e:
    print("Connection error:", e)
