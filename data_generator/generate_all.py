import pandas as pd
import os
from data_generator.customer import generate_customers
from data_generator.account import generate_accounts
from data_generator.transaction import generate_transactions

def generate_all(n_customers):
    customer_df = generate_customers(n_customers)
    account_df = pd.DataFrame(generate_accounts(customer_df))
    txn_df = pd.DataFrame(generate_transactions(account_df))

    return customer_df,account_df,txn_df

def save_csv(customers, accounts, transactions):
    os.makedirs("data",exist_ok = True)
    customers.to_csv("data/customers.csv", index=False)
    accounts.to_csv("data/accounts.csv", index=False)
    transactions.to_csv("data/transactions.csv", index=False)

def save_parquet(customers, accounts, transactions):
    customers.to_parquet("data/customers.parquet", index=False)
    accounts.to_parquet("data/accounts.parquet", index=False)
    transactions.to_parquet("data/transactions.parquet", index=False)
    

if __name__ == "__main__":
    customers, accounts, transactions = generate_all(1000)
    print(customers.shape, accounts.shape, transactions.shape)
    save_csv(customers,accounts,transactions)
    print("Saved 3 csv files!")
    save_parquet(customers,accounts,transactions)
    print("Saved 3 parquet files!")