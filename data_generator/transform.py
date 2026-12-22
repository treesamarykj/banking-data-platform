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

if __name__ == "__main__":

    df = fix_types(read_raw("transactions"))
    df = remove_duplicates(df)
    path = save_clean(df,"transactions")
    print(path)