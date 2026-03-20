import sqlite3
import pandas as pd

DB_PATH = "sales.db"

def load_csv_to_db(csv_path):
    """Loads a CSV file into SQLite database."""
    print(f"      Loading {csv_path} into database...")
    df = pd.read_csv(csv_path, encoding="latin-1")
    df.columns = df.columns.str.replace(" ", "_").str.replace("-", "_").str.lower()
    
    conn = sqlite3.connect(DB_PATH)
    df.to_sql("sales", conn, if_exists="replace", index=False)
    conn.close()
    
    print(f"      Loaded {len(df)} rows successfully.")
    return df.columns.tolist()

def get_schema():
    """Returns the schema of the sales table."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("PRAGMA table_info(sales)")
    columns = cursor.fetchall()
    conn.close()
    
    schema = "Table: sales\nColumns:\n"
    for col in columns:
        schema += f"  - {col[1]} ({col[2]})\n"
    return schema

def execute_sql(sql):
    """
    Executes a SQL query and returns (success, result/error).
    Returns a tuple: (True, DataFrame) or (False, error_message)
    """
    conn = sqlite3.connect(DB_PATH)
    try:
        df = pd.read_sql_query(sql, conn)
        conn.close()
        return True, df
    except Exception as e:
        conn.close()
        return False, str(e)