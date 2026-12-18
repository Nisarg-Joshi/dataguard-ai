from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE_DIR / "data" / "transactions.csv")

# Standardise category names
df["category"] = df["category"].str.strip().str.title()

# Remove duplicate transaction records
df = df.drop_duplicates(subset=["transaction_id"], keep="first").copy()

# Flag records requiring investigation
df["quality_status"] = "Valid"

invalid = (
    df["customer_id"].isna()
    | (df["amount"] < 0)
    | (df["amount"] == 0)
)

df.loc[invalid, "quality_status"] = "Review Required"

# Save cleaned dataset
output = BASE_DIR / "data" / "transactions_cleaned.csv"
df.to_csv(output, index=False)

print("DATA CLEANING SUMMARY")
print(f"Total records after deduplication: {len(df)}")
print(df["quality_status"].value_counts())
print(f"\nSaved to: {output}")