def bersihkan_transaksi(df):
    df = df.copy()
    df["price_clean"] = (
        df["price_rm"]
        .str.replace("RM", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
        .astype(float)
    )
    df = df.drop_duplicates(subset=["txn_id"], keep="first")
    return df
