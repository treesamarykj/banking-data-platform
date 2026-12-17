import pandas as pd
import os
from sqlalchemy import text
from data_generator.load_postgres import get_engine

def get_new_transactions(engine, watermark):

    new_txn_df = pd.read_sql(text("select * from transactions where txn_timestamp > :wm"),
                              engine, params={"wm": watermark})

    return new_txn_df

def save_raw(df, name):
    path = os.makedirs("data/raw", exist_ok=True)
    path = f"data/raw/{name}.parquet"
    df.to_parquet(path, index=False)
    

    return path
    

if __name__ == "__main__":

    df = get_new_transactions(get_engine(), "2026-12-01")
    path = save_raw(df,"transactions")
    print(path)
    print(len(df))
    print(df.dtypes)