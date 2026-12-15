from data_generator.customer import generate_customers
from data_generator.account import generate_accounts
import pandas as pd


def test_account_ids_are_unique():
    customers = generate_customers(100)
    accounts = pd.DataFrame(generate_accounts(customers))
    # your assertion here, like the customer ID test

def test_no_orphan_accounts():
    customers = generate_customers(100)
    accounts = pd.DataFrame(generate_accounts(customers))
    orphans = ~accounts["customer_id"].isin(customers["customer_id"])
    assert orphans.sum() == 0


def test_closed_accounts_have_zero_balance():
    customers = generate_customers(100)
    accounts = pd.DataFrame(generate_accounts(customers))
    closed = accounts[accounts["status"] == "CLOSED"]
    assert (closed["balance"] == 0).all()


def test_accounts_not_opened_before_customer_created():
    customers = generate_customers(100)
    accounts = pd.DataFrame(generate_accounts(customers))
    merged = accounts.merge(customers[["customer_id", "created_at"]], on="customer_id")
    assert (merged["opened_at"] >= merged["created_at"]).all()