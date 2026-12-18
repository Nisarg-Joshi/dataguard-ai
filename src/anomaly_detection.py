from pathlib import Path
import pandas as pd
from sklearn.ensemble import IsolationForest

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE_DIR / "data" / "transactions_cleaned.csv")

# Analyse only valid transactions
valid = df[df["quality_status"] == "Valid"].copy()

# Train anomaly detection model
model = IsolationForest(
    contamination=0.03,
    random_state=42
)

valid["anomaly_prediction"] = model.fit_predict(valid[["amount"]])

# Convert predictions into readable labels
valid["anomaly_status"] = valid["anomaly_prediction"].map({
    1: "Normal",
    -1: "Anomaly"
})

# Export detected anomalies
anomalies = valid[valid["anomaly_status"] == "Anomaly"]

output = BASE_DIR / "reports" / "detected_anomalies.csv"
anomalies.to_csv(output, index=False)

print("ANOMALY DETECTION REPORT")
print(f"Transactions analysed: {len(valid)}")
print(f"Anomalies detected: {len(anomalies)}")
print(f"\nSaved to: {output}")