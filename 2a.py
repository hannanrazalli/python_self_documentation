import pandas as pd

df_txn = pd.read_csv("raw_transactions_2.csv")
df_district = pd.read_csv("district_lookup_2.csv")

df_dedup = df_txn.drop_duplicates(subset="txn_id", keep="first")

df_dedup["price_clean"] = (
    df_dedup["price_rm"]
    .str.replace("RM", "")
    .str.replace(",", "")
    .str.strip()
    .astype(float)
)

df_dedup = df_dedup[df_dedup["price_clean"] > 0]

current_date = pd.Timestamp.today().date()
df_valid = df_dedup[pd.to_datetime(df_dedup["txn_date"]).dt.date <= current_date]

df_valid["district"] = df_valid["district"].str.strip().str.title()

print(df_valid)
