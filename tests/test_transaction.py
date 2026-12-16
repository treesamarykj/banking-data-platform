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