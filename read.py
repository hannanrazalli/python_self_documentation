import pandas as pd

from pipeline import bersihkan_transaksi

df = pd.read_csv("raw_transactions.csv")

df_clean = bersihkan_transaksi(df)

date_today = pd.Timestamp.today().date()
df_clean = df_clean[pd.to_datetime(df_clean["txn_date"]).dt.date <= date_today]

df_clean.to_csv("clean_transactions.csv", index=False)
print(df_clean)
