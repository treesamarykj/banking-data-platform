import polars as pl
import os

def read_raw(name):
    raw_pl = pl.read_parquet(f"data/raw/{name}_*.parquet")

    return raw_pl

def fix_types(df):
    return df.with_columns(pl.col("amount").cast(pl.Decimal(14, 2)))

def remove_duplicates(df):
    return df.unique(subset=["transaction_id"], keep="first")

def save_clean(df, name):
    os.makedirs("data/clean", exist_ok=True)
    path = f"data/clean/{name}.parquet"
    df.write_parquet(path)

    return path

def keep_latest(df, key, ts_col):
    df = df.sort(ts_col, descending=True).unique(subset=[key], keep="first", maintain_order=True)

    return df

if __name__ == "__main__":

    df = fix_types(read_raw("transactions"))
    df = remove_duplicates(df)
    path = save_clean(df, "transactions")
    print(path)

    acc = keep_latest(read_raw("accounts"), "account_id", "last_updated_ts")
    acc_path = save_clean(acc, "accounts")
    print(acc_path)

    cust_df = keep_latest(read_raw("customers"), "customer_id", "last_updated_ts")
    cust_path  = save_clean(cust_df, "customers")
    print(cust_path)
    print(cust_df.shape)