import pandas as pd

df = pd.read_csv("raw_transactions.csv")

df_price = (
    df["price_rm"]
    .str.replace("RM", "")
    .str.replace(",", "")
    .str.strip()
    .astype(float)
    .sum()
)

print(df_price)
