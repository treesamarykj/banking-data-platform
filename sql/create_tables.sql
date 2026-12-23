CREATE TABLE IF NOT EXISTS customers (
    customer_id VARCHAR(7) PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    email VARCHAR(100),
    city VARCHAR(50),
    kyc_status VARCHAR(10),	
    phone VARCHAR(20),
    created_at TIMESTAMP,	
    date_of_birth DATE,
    last_updated_ts TIMESTAMP DEFAULT now()
);

CREATE TABLE IF NOT EXISTS accounts(
    account_id VARCHAR(8) PRIMARY KEY,
    customer_id	VARCHAR(7),
    account_type VARCHAR(15),
    status VARCHAR(10),	
    opened_at TIMESTAMP,
    balance	NUMERIC(14,2),
    closed_at TIMESTAMP,
    last_updated_ts TIMESTAMP DEFAULT now(),
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

CREATE TABLE IF NOT EXISTS transactions(
    transaction_id VARCHAR(10) PRIMARY KEY,
    account_id VARCHAR(8),
    txn_type VARCHAR(6),	
    amount NUMERIC(14,2),
    channel VARCHAR(10),
    txn_timestamp TIMESTAMP,
    FOREIGN KEY (account_id) REFERENCES accounts(account_id)
);


