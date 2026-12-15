import numpy as np
from faker import Faker
import pandas as pd

Faker.seed(42)
np.random.seed(42)
fake = Faker("en_IN")


def generate_account(account_number, customer_id):
    return {
        "account_id": f"A{account_number:07d}",
        "customer_id": customer_id,
        "account_type": np.random.choice(["SAVINGS", "CURRENT", "FIXED_DEPOSIT"], p=[0.70, 0.20, 0.10]),
        "status": np.random.choice(["ACTIVE", "DORMANT", "CLOSED"], p=[0.88, 0.08, 0.04]),
    }


def generate_accounts(customer_ids):
    accounts = []
    account_number = 1
    for customer_id in customer_ids:
        how_many = np.random.randint(1, 4)
        for _ in range(how_many):
            accounts.append(generate_account(account_number, customer_id))
            account_number += 1
    return accounts


if __name__ == "__main__":
    from data_generator.customer import generate_customers

    customers = generate_customers(1000)
    accounts = generate_accounts(customers["customer_id"])

    accounts_df = pd.DataFrame(accounts)
    print(accounts_df.head())
    print(accounts_df["account_type"].value_counts())

    orphans = ~accounts_df["customer_id"].isin(customers["customer_id"])
    print("Orphan accounts:", orphans.sum())