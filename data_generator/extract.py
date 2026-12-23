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

def get_new_accounts(engine, watermark):

    new_acc_df = pd.read_sql(text("select * from accounts where last_updated_ts > :wm"),
                             engine, params={"wm": watermark})

    return new_acc_df

def get_new_customers(engine, watermark):
    new_cust_df = pd.read_sql(text("select * from customers where last_updated_ts > :wm"),
                             engine, params={"wm": watermark})

    return new_cust_df

def extract_table(name, get_fn, watermark_col):
    wm = read_watermark(name)
    print("wm:", wm)
    df = get_fn(get_engine(), wm)
    if not df.empty:
        path = save_raw(df, name)
        print("path:",path)
        write_watermark(name, str(df[watermark_col].max()))
    else:
        print("No new rows")

    return len(df)

def save_raw(df, name):
    os.makedirs("data/raw", exist_ok=True)
    run_ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = f"data/raw/{name}_{run_ts}.parquet"
    df.to_parquet(path, index=False)

    return path

def read_watermark(name):
    file = f"data/watermark_{name}.json"
    if os.path.exists(file):
        with open(file) as f:
            return json.load(f)["watermark"]
    else:
        return "1900-01-01"

def write_watermark(name,value):
    path = f"data/watermark_{name}.json"
    with open(path, "w") as f:
        json.dump({"watermark": value}, f)

if __name__ == "__main__":
    print(extract_table("transactions", get_new_transactions, "txn_timestamp"))
    print(extract_table("accounts", get_new_accounts, "last_updated_ts"))
    print(extract_table("customers", get_new_customers, "last_updated_ts"))
    