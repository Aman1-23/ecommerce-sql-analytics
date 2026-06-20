"""
load_csv_to_mysql.py
---------------------
Loads the raw e-commerce CSV files into a MySQL database, auto-inferring
column types from each DataFrame and bulk-inserting rows.

Usage:
    1. Copy `.env.example` to `.env` and fill in your MySQL credentials.
    2. Place the CSV files listed in CSV_FILES inside the `data/` folder
       (see data/README.md for the expected schema / source).
    3. Run:  python scripts/load_csv_to_mysql.py
"""

import os
import pandas as pd
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

# Map of source CSV -> destination MySQL table
CSV_FILES = [
    ("customers.csv", "customers"),
    ("orders.csv", "orders"),
    ("sales.csv", "sales"),
    ("products.csv", "products"),
    ("delivery.csv", "delivery"),
    ("payments.csv", "payments"),
]

DATA_DIR = os.getenv("DATA_DIR", "data")


def get_sql_type(dtype) -> str:
    """Map a pandas dtype to a reasonable MySQL column type."""
    if pd.api.types.is_integer_dtype(dtype):
        return "INT"
    if pd.api.types.is_float_dtype(dtype):
        return "FLOAT"
    if pd.api.types.is_bool_dtype(dtype):
        return "BOOLEAN"
    if pd.api.types.is_datetime64_any_dtype(dtype):
        return "DATETIME"
    return "TEXT"


def clean_columns(df: pd.DataFrame) -> pd.DataFrame:
    df.columns = [
        col.strip().replace(" ", "_").replace("-", "_").replace(".", "_")
        for col in df.columns
    ]
    return df


def load_csv_to_table(cursor, csv_path: str, table_name: str) -> None:
    print(f"Processing {csv_path} -> `{table_name}`")

    df = pd.read_csv(csv_path)
    df = df.where(pd.notnull(df), None)
    df = clean_columns(df)

    null_counts = df.isnull().sum()
    if null_counts.any():
        print(f"  Null values found:\n{null_counts[null_counts > 0]}")

    columns_ddl = ", ".join(f"`{col}` {get_sql_type(df[col].dtype)}" for col in df.columns)
    cursor.execute(f"CREATE TABLE IF NOT EXISTS `{table_name}` ({columns_ddl})")

    col_list = ", ".join(f"`{col}`" for col in df.columns)
    placeholders = ", ".join(["%s"] * len(df.columns))
    insert_sql = f"INSERT INTO `{table_name}` ({col_list}) VALUES ({placeholders})"

    rows = [tuple(None if pd.isna(v) else v for v in row) for row in df.itertuples(index=False)]
    cursor.executemany(insert_sql, rows)

    print(f"  Inserted {len(rows)} rows into `{table_name}`")


def main() -> None:
    conn = mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME", "ecommerce"),
    )
    cursor = conn.cursor()

    try:
        for csv_file, table_name in CSV_FILES:
            file_path = os.path.join(DATA_DIR, csv_file)
            if not os.path.exists(file_path):
                print(f"Skipping `{table_name}`: {file_path} not found")
                continue
            load_csv_to_table(cursor, file_path, table_name)
            conn.commit()
    finally:
        cursor.close()
        conn.close()
        print("Done. Connection closed.")


if __name__ == "__main__":
    main()
