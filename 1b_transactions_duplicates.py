import pandas as pd

df = pd.read_csv("raw_transactions.csv")

df_sort = df.sort_values("source_batch", ascending=False)
df_dedup = df_sort.drop_duplicates(subset=["txn_id"], keep="first").sort_values(
    "txn_id"
)
print(df_dedup)
