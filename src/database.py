
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "database" / "analytics.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    return connection


def execute_query(query):
    connection = get_connection()

    try:
        result = connection.execute(query)
        rows = result.fetchall()
        columns = [description[0] for description in result.description]
        return columns, rows

    finally:
        connection.close()
