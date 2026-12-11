import pandas as pd


def test_pipeline_2():
    df = pd.read_csv("cleaned_transactions_2.csv")

    current_date = pd.Timestamp.today().date()
    txn_date = df["txn_date"] = pd.to_datetime(df["txn_date"]).dt.date

    assert len(df) > 0, "ERROR: No data available in dataframe!"
    assert df["txn_id"].duplicated().sum() == 0, "DUPLICATED: Duplicate ID found!"
    assert df["txn_id"].isna().sum() == 0, "ERROR: Null txn_id found!"
    assert (df["price_clean"] > 0).all(), "ERROR: Invalid price clean!"
    assert (txn_date <= current_date).all(), "ERROR: Future date found!"
