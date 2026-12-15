from data_generator.customer import generate_customers


def test_row_count():
    df = generate_customers(100)
    assert len(df) == 100

def test_customer_ids_are_unique():
    df = generate_customers(100)
    assert df["customer_id"].is_unique


def test_kyc_status_values_are_valid():
    df = generate_customers(100)
    assert set(df["kyc_status"]).issubset({"VERIFIED", "PENDING", "REJECTED"})