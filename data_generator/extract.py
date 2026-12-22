import pandas as pd
import os
import json
from sqlalchemy import text
from datetime import datetime
from data_generator.load_postgres import get_engine

def get_new_transactions(engine, watermark):

    new_txn_df = pd.read_sql(text("select * from transactions where txn_timestamp > :wm"),
                              engine, params={"wm": watermark})

    return new_txn_df

def save_raw(df, name):
    os.makedirs("data/raw", exist_ok=True)
    run_ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = f"data/raw/{name}_{run_ts}.parquet"
    df.to_parquet(path, index=False)

    return path

def read_watermark():
    file = "data/watermark.json"
    if os.path.exists(file):
        with open(file) as f:
            return json.load(f)["watermark"]
    else:
        return "1900-01-01"

def write_watermark(value):
    path = "data/watermark.json"
    with open(path, "w") as f:
        json.dump({"watermark": value}, f)

if __name__ == "__main__":
    wm = read_watermark()
    print("Watermark:", wm)
    df = get_new_transactions(get_engine(), wm)

    if not df.empty:
        path = save_raw(df, "transactions")
        write_watermark(str(df["txn_timestamp"].max()))
        print(path)
    else:
        print("No new rows")

    print(len(df))