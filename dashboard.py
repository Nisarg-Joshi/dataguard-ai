from pathlib import Path
import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent

st.set_page_config(page_title="DataGuard AI", layout="wide")

st.title("DataGuard AI")
st.subheader("Business Data Quality & Revenue Analytics")
st.caption("Demonstration using synthetic transaction data")

df = pd.read_csv(BASE_DIR / "data" / "transactions_cleaned.csv")

valid = df[
    (df["quality_status"] == "Valid")
    & (df["status"] == "Completed")
].copy()

col1, col2, col3 = st.columns(3)

col1.metric("Total Transactions", len(df))
col2.metric("Valid Transactions", (df["quality_status"] == "Valid").sum())
col3.metric("Records Requiring Review", (df["quality_status"] == "Review Required").sum())

st.divider()

st.subheader("Revenue by Category")

revenue = valid.groupby("category")["amount"].sum().sort_values(ascending=False)
st.bar_chart(revenue)

st.subheader("Transaction Status Distribution")
st.bar_chart(df["status"].value_counts())

st.subheader("Data Quality Exceptions")
exceptions = df[df["quality_status"] == "Review Required"]
st.dataframe(exceptions, use_container_width=True)

st.download_button(
    "Download Exceptions CSV",
    data=exceptions.to_csv(index=False),
    file_name="exceptions.csv",
    mime="text/csv"
)
st.divider()

st.subheader("Machine Learning: Anomaly Detection")

anomalies = pd.read_csv(
    BASE_DIR / "reports" / "detected_anomalies.csv"
)

col1, col2 = st.columns(2)

col1.metric("Transactions Analysed", 980)
col2.metric("Anomalies Detected", len(anomalies))

st.dataframe(anomalies, use_container_width=True)

st.download_button(
    "Download Detected Anomalies",
    data=anomalies.to_csv(index=False),
    file_name="detected_anomalies.csv",
    mime="text/csv"
)