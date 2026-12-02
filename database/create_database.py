
import pandas as pd
import sqlite3
from pathlib import Path

# Get project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database location
DB_PATH = BASE_DIR / "database" / "analytics.db"

# Connect to SQLite database
connection = sqlite3.connect(DB_PATH)

# CSV datasets
datasets = {
    "sales": "sales.csv",
    "products": "products.csv",
    "customers": "customers.csv",
    "employees": "employees.csv",
    "finance": "finance.csv"
}

# Load CSV files into database tables
for table_name, file_name in datasets.items():

    csv_path = BASE_DIR / "data" / file_name

    df = pd.read_csv(csv_path)

    df.to_sql(
        table_name,
        connection,
        if_exists="replace",
        index=False
    )

    print(f"{table_name} table created successfully!")

# Display available tables
cursor = connection.cursor()

cursor.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
)

print("\nDatabase tables:")

for table in cursor.fetchall():
    print(table[0])

connection.close()

print("\nDatabase created successfully!")
