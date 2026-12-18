from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE_DIR / "data" / "transactions_cleaned.csv")

# Analyse only valid, completed transactions
valid = df[
    (df["quality_status"] == "Valid")
    & (df["status"] == "Completed")
].copy()

# Calculate revenue by category
revenue = (
    valid.groupby("category", as_index=False)
    .agg(
        transaction_count=("transaction_id", "count"),
        total_revenue=("amount", "sum"),
        average_transaction=("amount", "mean")
    )
    .sort_values("total_revenue", ascending=False)
)

revenue["total_revenue"] = revenue["total_revenue"].round(2)
revenue["average_transaction"] = revenue["average_transaction"].round(2)

output = BASE_DIR / "reports" / "revenue_by_category.csv"
revenue.to_csv(output, index=False)

print("REVENUE ANALYSIS")
print(revenue.to_string(index=False))
print(f"\nSaved to: {output}")