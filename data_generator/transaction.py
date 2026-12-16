import numpy as np
import pandas as pd
from faker import Faker

Faker.seed(42)
np.random.seed(42)
fake = Faker("en_IN")


def generate_transactions(accounts):
    transactions = []
    transaction_number = 1
    for account in accounts.itertuples():
        how_many = np.random.randint(5, 21)
        for _ in range(how_many):
            transactions.append(generate_transaction(transaction_number, account.account_id, account.opened_at, account.closed_at))
            transaction_number+= 1
    return transactions


def generate_transaction(transaction_number, account_id,opened_at, closed_at):
    end_date = "now" if pd.isna(closed_at) else closed_at
    txn_timestamp = fake.date_time_between(start_date= opened_at, end_date=end_date)
    return{
        "transaction_id": f"T{transaction_number:09d}",
        "account_id":account_id,
        "txn_type":np.random.choice(["DEBIT","CREDIT"],p = [0.65, 0.35]),
        "amount":round(float(np.random.lognormal(mean=6, sigma=1)), 2),
        "channel":np.random.choice(["UPI", "ATM", "NEFT", "CARD", "BRANCH"], p = [0.35,0.2,0.15,0.15,0.15]),
        "txn_timestamp":txn_timestamp,

    }
if __name__=="__main__":
    from data_generator.customer import generate_customers
    from data_generator.account import generate_accounts

    customers = generate_customers(100)
    accounts = pd.DataFrame(generate_accounts(customers))

    transactions = generate_transactions(accounts)
    
    print(len(transactions))