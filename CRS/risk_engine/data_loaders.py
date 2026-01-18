import pandas as pd

REQUIRED_COLUMNS = [
    "order_id",
    "customer_id",
    "customer_phone",
    "order_date",
    "order_value",
    "product_category",
    "payment_method",
    "pincode",
    "order_status",
    "is_returned",
    "return_reason",
]


def load_orders(csv_path: str) -> pd.DataFrame:
    """
    Loads raw order data from CSV and validates schema.
    No transformations beyond basic type safety.
    """

    df = pd.read_csv(csv_path)

    missing = set(REQUIRED_COLUMNS) - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    return df
