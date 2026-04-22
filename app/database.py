import sqlite3
import pandas as pd
from app.config import DB_PATH

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def run_query(sql: str) -> pd.DataFrame:
    conn = get_connection()
    try:
        return pd.read_sql_query(sql, conn)
    finally:
        conn.close()

def get_schema_info() -> dict[str, list[str]]:
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = [row[0] for row in cur.fetchall()]

        schema = {}
        for table in tables:
            cur.execute(f"PRAGMA table_info({table});")
            schema[table] = [row[1] for row in cur.fetchall()]

        return schema
    finally:
        conn.close()