import pandas as pd


def test_pipeline():
    df = pd.read_csv("clean_transactions.csv")

    txn_date = pd.to_datetime(df["txn_date"]).dt.date
    today_date = pd.Timestamp.today().date()

    assert len(df) > 0, "Error: No data"
    assert (txn_date <= today_date).all(), "Error: Future date exists"
