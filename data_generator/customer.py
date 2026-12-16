from faker import Faker
import pandas as pd
import numpy as np
import os


Faker.seed(42)
np.random.seed(42)
fake = Faker("en_IN")


def generate_customer(customer_number):
    first_name = fake.first_name()
    last_name = fake.last_name()
    return {
        "customer_id": f"C{customer_number:06d}",
        "first_name": first_name,
        "last_name": last_name,
        "email": f"{first_name}.{last_name}@example.com".lower(),
        "city": fake.city(),
        "kyc_status": np.random.choice(["VERIFIED","PENDING","REJECTED"],p = [0.85, 0.12, 0.03]),
        "phone": "+91 " + fake.random_element(["6", "7", "8", "9"]) + fake.numerify("#########"),
        "created_at": fake.date_time_between(start_date="-6y", end_date="now"),
        "date_of_birth": fake.date_of_birth(minimum_age=18, maximum_age=80),
    }


def generate_customers(n):
    return pd.DataFrame([generate_customer(i) for i in range(1, n + 1)])


if __name__ == "__main__":
    df = generate_customers(1000)
    df["date_of_birth"] = pd.to_datetime(df["date_of_birth"])
    # os.makedirs("data", exist_ok=True)
    # df.to_csv("data/customers.csv", index=False)
    # print("Saved", len(df), "customers")