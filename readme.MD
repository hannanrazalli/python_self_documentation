# TO READ
df = pd.read_csv("xxxx.csv")

# TO REPLACE OR REMOVE SPACES
df_price = df["price"].str.replace("RM", "")
df_price = df["price"].str.strip()
tx_["district"] = tx["district"].replace({
    "K.Selangor" : "Kuala Selangor"
})

# TO SUM AND CHANGE DATA TYPE TO FLOAT OR INT
df_sum = df_price.astype(float).sum()
df_sum = df_price.astype(int).sum()

# TO SORT VALUES DESCENDING ORDER
df_sort = df.sort_values("source_batch", ascending=False)

# TO DROP DUPLICATES
df_dedup = df.drop_duplicates(subset=["txn_id"], keep="first")

# TO MERGE
df_merge = df_txn.merge(
    df_district,
    on=["district", "state"],
    how="left",
    validate="many_to_one"
)

# TO USE FILTER
df_valid = df_merge[df_merge["built_up_sqm"] > 1]

condo_petaling = df_merged[
    (df_merged["property_type"] == "Condo")
    & (df_merged["district"] == "Petaling")
    & (~df_merged["remarks"].str.contains("En bloc", case=False, na=False)) --> *~ means to exclude the df_merged*
]

# TO USE AGGREGATIONS
summary = df_valid.groupby("district").agg(
    total = ("district", "count"), *# ("COLUMN", "AGGREGATION")*
    average = ("price", "mean"),
    average = ("price", "median"),
).reset_index()

count ---> total rows (ignore NaN)
size ---> total rows (include NaN)
sum
mean
median
min
max


OR


summary = df_valid.groupby("district")["price_clean"].mean().reset_index()

# TO RENAME COLUMN
df_valid = df_valid.rename(columns={"price_rm" : "price"})

## Must store the value in df or use ", inplace=True"
df_valid.rename(columns={"price_rm": "price"}, inplace=True)

# TO WRITE
df.to_csv("clean_transactions.csv", index=False)

# TO CHECK NULL & TO COUNT
df["txn"].isna()
df["txn"].isna().sum()
df["txn"].isna().sum() == 0

# TO CHECK DUPLICATE & COUNT
df["txn"].duplicated()
df["txn"].duplicated().sum()
df["txn"].duplicated().sum() == 0

# TO GET TIME & DATE
pd.Timestamp.now()                          *--> Date & Time*
pd.Timestamp.today().date()                 *--> Date*
pd.to_datetime(df["txn_date"]).dt.date      *--> Cast date column to date*