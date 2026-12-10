import pandas as pd

df_district = pd.read_csv("districts_lookup.csv")
df_txn = pd.read_csv("raw_transactions.csv")

df_txn["district"] = df_txn["district"].replace({"K. Selangor": "Kuala Selangor"})

df_merge = df_txn.merge(df_district, on=["district", "state"], how="left")

df_merge["built_up_sqm"] = df_merge["built_up_sqm"].fillna(0).astype(int)

df_merge["price_rm"] = (
    df_merge["price_rm"]
    .str.replace("RM", "")
    .str.replace(",", "")
    .str.strip()
    .astype(float)
)

print(df_merge)
