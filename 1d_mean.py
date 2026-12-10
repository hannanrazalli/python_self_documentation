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

df_valid = df_merge[df_merge["built_up_sqm"] > 1]
df_valid["price_per_size"] = df_valid["price_rm"] / df_valid["built_up_sqm"]

df_valid["flag"] = (df_valid["state"] == "Selangor").astype(int)

summary = (
    df_valid.groupby("district")
    .agg(
        total=("district", "count"),
        average=("price_rm", "mean"),
        median=("price_rm", "median"),
    )
    .reset_index()
)

df_valid.rename(columns={"price_rm": "price"}, inplace=True)

print(df_valid)
print(summary)
