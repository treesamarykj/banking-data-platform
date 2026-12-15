from data_generator.customer import generate_customers
from data_generator.account import generate_accounts
import pandas as pd


def test_account_ids_are_unique():
    customers = generate_customers(100)
    accounts = pd.DataFrame(generate_accounts(customers["customer_id"]))
    # your assertion here, like the customer ID test

def test_no_orphan_accounts():
    customers = generate_customers(100)
    accounts = pd.DataFrame(generate_accounts(customers["customer_id"]))
    orphans = ~accounts["customer_id"].isin(customers["customer_id"])
    assert orphans.sum() == 0