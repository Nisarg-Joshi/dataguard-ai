from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
df = pd.read_csv(BASE_DIR / "data" / "transactions.csv")

valid_categories = {
    "Electronics", "Clothing", "Groceries", "Home"
}

checks = {
    "Missing customer ID": df["customer_id"].isna(),
    "Duplicate transaction ID": df["transaction_id"].duplicated(keep="first"),
    "Negative transaction amount": df["amount"] < 0,
    "Invalid category": ~df["category"].isin(valid_categories)
}

report = pd.DataFrame({
    "check": list(checks.keys()),
    "issue_count": [int(mask.sum()) for mask in checks.values()]
})

print("\nDATA QUALITY REPORT")
print(report.to_string(index=False))

output = BASE_DIR / "reports" / "data_quality_report.csv"
report.to_csv(output, index=False)

print(f"\nReport saved to: {output}")