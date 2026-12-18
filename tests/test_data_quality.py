from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE_DIR / "data" / "transactions_cleaned.csv")


def test_no_duplicate_transactions():
    assert df["transaction_id"].duplicated().sum() == 0


def test_valid_categories():
    expected = {"Electronics", "Clothing", "Groceries", "Home"}
    assert set(df["category"].unique()).issubset(expected)


def test_valid_records_have_customer_ids():
    valid = df[df["quality_status"] == "Valid"]
    assert valid["customer_id"].notna().all()


def test_valid_records_have_positive_amounts():
    valid = df[df["quality_status"] == "Valid"]
    assert (valid["amount"] > 0).all()


def test_total_records():
    assert len(df) == 1000