import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv

# Locate the project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load database configuration
load_dotenv(PROJECT_ROOT / ".env")

CSV_PATH = PROJECT_ROOT / "subjective" / "wellness" / "wellness_clean.csv"

# Establish database connection
with psycopg.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
) as conn:

    with conn.cursor() as cur:
        # cur.execute("SELECT current_database(), current_user;")
        # print(cur.fetchone())

        # cur.execute("SELECT COUNT(*) FROM staging.wellness;")
        # print(cur.fetchone())

        # Remove existing staging records
        cur.execute("TRUNCATE TABLE staging.wellness;")

        # Load CSV data into the staging.wellness table
        with cur.copy("""
            COPY staging.wellness (
                date,
                player_name,
                readiness,
                sleep_duration,
                sleep_quality,
                fatigue,
                mood,
                soreness,
                stress
            )
            FROM STDIN
            WITH (FORMAT CSV, HEADER TRUE)
        """) as copy:

            with CSV_PATH.open("rb") as file:
                while chunk := file.read(65536):
                    copy.write(chunk)

        cur.execute("SELECT COUNT(*) FROM staging.wellness;")
        print("Total records:", cur.fetchone()[0])

