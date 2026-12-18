from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 1000

data = pd.DataFrame({
    "transaction_id": [f"TXN{i:05d}" for i in range(1, n + 1)],
    "customer_id": [f"C{v:04d}" for v in rng.integers(1, 301, n)],
    "transaction_date": pd.to_datetime("2026-01-01")
        + pd.to_timedelta(rng.integers(0, 330, n), unit="D"),
    "amount": np.round(rng.lognormal(4, 0.8, n), 2),
    "category": rng.choice(
        ["Electronics", "Clothing", "Groceries", "Home"],
        n
    ),
    "status": rng.choice(
        ["Completed", "Pending", "Refunded"],
        n,
        p=[0.8, 0.15, 0.05]
    )
})

# Introduce deliberate data-quality problems
data.loc[10:19, "customer_id"] = None
data.loc[30:39, "amount"] = -100
data.loc[50:59, "category"] = "electronics"

# Add duplicate records
data = pd.concat([data, data.iloc[100:110]], ignore_index=True)

output = Path(__file__).resolve().parent.parent / "data" / "transactions.csv"
data.to_csv(output, index=False)

print(f"Generated {len(data)} synthetic transaction records.")
print(f"Saved to: {output}")