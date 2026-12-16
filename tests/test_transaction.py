import pandas as pd
from data_generator.transaction import generate_transactions
from data_generator.account import generate_accounts
from data_generator.customer import generate_customers

def test_transaction_ids_are_unique():
    cust_df = generate_customers(100)
    acc_df = pd.DataFrame(generate_accounts(cust_df))
    txn_df = pd.DataFrame(generate_transactions(acc_df))
    assert txn_df["transaction_id"].is_unique

def test_no_orphan_transactions():
    cust_df = generate_customers(100)
    acc_df = pd.DataFrame(generate_accounts(cust_df))
    txn_df = pd.DataFrame(generate_transactions(acc_df))
    orphans = ~ txn_df["account_id"].isin(acc_df["account_id"])
    assert orphans.sum() == 0

def test_transactions_not_before_account_opened():
    cust_df = generate_customers(100)
    acc_df = pd.DataFrame(generate_accounts(cust_df))
    txn_df = pd.DataFrame(generate_transactions(acc_df))
    merged = txn_df.merge(acc_df[["account_id","opened_at","closed_at"]], on = "account_id")
    assert (merged["txn_timestamp"] >= merged["opened_at"]).all()

def test_transactions_not_after_account_closed():
    cust_df = generate_customers(100)
    acc_df = pd.DataFrame(generate_accounts(cust_df))
    txn_df =pd.DataFrame(generate_transactions(acc_df))
    merged = txn_df.merge(acc_df[["account_id","closed_at"]], on = "account_id")
    closed = merged[merged["closed_at"].notna()]
    assert (closed["txn_timestamp"] <= closed["closed_at"]).all()