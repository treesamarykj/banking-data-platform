from sqlalchemy import create_engine, text
from data_generator.generate_all import generate_all

def get_engine():
    user = "postgres"
    password = "bankpass"
    host = "localhost"
    port = 5433
    database = "bankdb"
    url = f"postgresql+psycopg://{user}:{password}@{host}:{port}/{database}"

    return create_engine(url)

def load_customers(customers_df, engine):
    customers_df.to_sql("customers", engine, if_exists = "append", index = False)

def load_accounts(accounts_df, engine):
    accounts_df.to_sql("accounts", engine, if_exists = "append", index = False)

def load_transactions(txn_df, engine):
    txn_df.to_sql("transactions", engine, if_exists = "append", index = False)
    
if __name__ == "__main__":

    engine = get_engine()
    customer_df,account_df,txn_df = generate_all(1000)

    load_customers(customer_df,engine)
    load_accounts(account_df,engine)
    load_transactions(txn_df,engine)

    with engine.connect() as conn:
        print(conn.execute(text("SELECT count(*) FROM customers")).scalar())
        print(conn.execute(text("SELECT count(*) FROM accounts")).scalar())
        print(conn.execute(text("SELECT count(*) FROM transactions")).scalar())
        