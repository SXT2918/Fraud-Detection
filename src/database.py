"""
Loads creditcard.csv into a SQLite database for SQL-based investigation.
Run: python src/database.py
"""
import sqlite3
import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"
CSV_PATH  = DATA_DIR / "creditcard.csv"
DB_PATH   = DATA_DIR / "fraud.db"


def build_database():
    if not CSV_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found at {CSV_PATH}\n"
            "Download from: https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud\n"
            "Place creditcard.csv inside the data/ folder."
        )

    print("Loading CSV...")
    df = pd.read_csv(CSV_PATH)
    print(f"  {len(df):,} rows, {df.shape[1]} columns")
    print(f"  Fraud cases: {df['Class'].sum():,} ({df['Class'].mean()*100:.3f}%)")

    # Add a derived hour column for time-based queries
    df["hour"] = (df["Time"] // 3600 % 24).astype(int)

    print(f"Writing to {DB_PATH}...")
    conn = sqlite3.connect(DB_PATH)
    df.to_sql("transactions", conn, if_exists="replace", index=False)

    # Create a summary view for Tableau export
    conn.execute("""
        CREATE VIEW IF NOT EXISTS hourly_summary AS
        SELECT
            hour,
            COUNT(*)       AS total_transactions,
            SUM(Class)     AS fraud_count,
            COUNT(*) - SUM(Class) AS legit_count,
            ROUND(SUM(Class) * 100.0 / COUNT(*), 4) AS fraud_rate_pct,
            ROUND(AVG(Amount), 2) AS avg_amount
        FROM transactions
        GROUP BY hour
        ORDER BY hour
    """)
    conn.commit()
    conn.close()
    print("Done. Database ready at data/fraud.db")


if __name__ == "__main__":
    build_database()
