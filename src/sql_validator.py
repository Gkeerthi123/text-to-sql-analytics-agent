
import sqlite3
from pathlib import Path

# Database path
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "analytics.db"


def validate_sql(sql):
    try:
        # Remove extra spaces
        sql = sql.strip()

        # Allow only SELECT queries
        if not sql.upper().startswith("SELECT"):
            return False, "Only SELECT queries are allowed."

        # Prevent multiple SQL statements
        cleaned_sql = sql.rstrip(";").strip()

        if ";" in cleaned_sql:
            return False, "Multiple SQL statements are not allowed."

        # Check SQL syntax and table/column names
        connection = sqlite3.connect(DB_PATH)

        try:
            connection.execute(
                "EXPLAIN QUERY PLAN " + cleaned_sql
            )
        finally:
            connection.close()

        return True, "SQL query is valid."

    except sqlite3.Error as error:
        return False, str(error)
