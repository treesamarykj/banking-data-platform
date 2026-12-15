import numpy as np
from faker import Faker
import pandas as pd

Faker.seed(42)
np.random.seed(42)
fake = Faker("en_IN")


def generate_account(account_number, customer_id, customer_created_at):
    status = np.random.choice(["ACTIVE", "DORMANT", "CLOSED"], p=[0.88, 0.08, 0.04])
    opened_at = fake.date_time_between(start_date=customer_created_at, end_date="now")
    balance = 0.0 if status == "CLOSED" else round(float(np.random.lognormal(mean=9, sigma=1.2)), 2)
    closed_at = fake.date_time_between(start_date=opened_at, end_date="now") if status == "CLOSED" else None
    return {
        "account_id": f"A{account_number:07d}",
        "customer_id": customer_id,
        "account_type": np.random.choice(["SAVINGS", "CURRENT", "FIXED_DEPOSIT"], p=[0.70, 0.20, 0.10]),
        "status": status,
        "opened_at": opened_at,
        "balance": balance,
        "closed_at": closed_at,
    }


def generate_accounts(customers):
    accounts = []
    account_number = 1
    for customer in customers.itertuples():
        how_many = np.random.randint(1, 4)
        for _ in range(how_many):
            accounts.append(generate_account(account_number, customer.customer_id, customer.created_at))
            account_number += 1
    return accounts


if __name__ == "__main__":
    from data_generator.customer import generate_customers

    customers = generate_customers(1000)
    accounts = generate_accounts(customers)

    accounts_df = pd.DataFrame(accounts)
    print(accounts_df.head())
    print(accounts_df["account_type"].value_counts())

    orphans = ~accounts_df["customer_id"].isin(customers["customer_id"])
    print("Orphan accounts:", orphans.sum())

    print(accounts_df[accounts_df["status"] == "CLOSED"].head(3))