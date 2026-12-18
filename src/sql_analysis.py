from pathlib import Path
import sqlite3
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE_DIR / "data" / "transactions_cleaned.csv")

# Create SQLite database
db_path = BASE_DIR / "data" / "dataguard.db"

with sqlite3.connect(db_path) as conn:
    df.to_sql("transactions", conn, if_exists="replace", index=False)

    query = """
    SELECT
        category,
        COUNT(*) AS transaction_count,
        ROUND(SUM(amount), 2) AS total_revenue,
        ROUND(AVG(amount), 2) AS average_transaction
    FROM transactions
    WHERE quality_status = 'Valid'
      AND status = 'Completed'
    GROUP BY category
    ORDER BY total_revenue DESC;
    """

    results = pd.read_sql_query(query, conn)

output = BASE_DIR / "reports" / "sql_revenue_analysis.csv"
results.to_csv(output, index=False)

print("SQL REVENUE ANALYSIS")
print(results.to_string(index=False))
print(f"\nSaved to: {output}")