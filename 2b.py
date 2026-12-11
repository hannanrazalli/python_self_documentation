import pandas as pd

df_txn = pd.read_csv("raw_transactions_2.csv")
df_district = pd.read_csv("district_lookup_2.csv")


txn_dedup = df_txn.drop_duplicates(subset="txn_id", keep="first")

txn_dedup["price_clean"] = (
    txn_dedup["price_rm"]
    .str.replace("RM", "")
    .str.replace(",", "")
    .str.strip()
    .astype(float)
)

txn_dedup = txn_dedup[txn_dedup["price_clean"] > 0]

current_date = pd.Timestamp.today().date()
txn_valid = txn_dedup[pd.to_datetime(txn_dedup["txn_date"]).dt.date <= current_date]

txn_valid["district"] = txn_valid["district"].str.strip().str.title()

district_dedup = df_district.drop_duplicates(subset="district", keep="first")

df_merged = txn_valid.merge(
    district_dedup, on="district", how="left", validate="many_to_one"
)

condo_petaling = df_merged[
    (df_merged["property_type"] == "Condo")
    & (df_merged["district"] == "Petaling")
    & (~df_merged["remarks"].str.contains("En bloc", case=False, na=False))
]

median_petaling_condo = condo_petaling["price_clean"].median()

df_merged.to_csv("cleaned_transactions_2.csv", index=False)
