from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE_DIR / "data" / "transactions_cleaned.csv")

# Select records requiring investigation
exceptions = df[df["quality_status"] == "Review Required"].copy()

# Identify the reason for each exception
def identify_issue(row):
    issues = []

    if pd.isna(row["customer_id"]):
        issues.append("Missing Customer ID")

    if row["amount"] <= 0:
        issues.append("Invalid Transaction Amount")

    return "; ".join(issues)

exceptions["issue_reason"] = exceptions.apply(identify_issue, axis=1)

output = BASE_DIR / "reports" / "exceptions.csv"
exceptions.to_csv(output, index=False)

print("EXCEPTION REPORT")
print(f"Total exceptions: {len(exceptions)}")
print(exceptions["issue_reason"].value_counts())
print(f"\nSaved to: {output}")